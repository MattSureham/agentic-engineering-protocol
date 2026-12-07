"""Prepare the isolated DeepSeek profile offline. --execute needs a fresh live grant."""
import argparse
import hashlib
import importlib.util
import json
import os
import re
from pathlib import Path
import shutil
import signal
import sqlite3
import subprocess
import sys
import tempfile
import time
import tomllib

from capture import capture

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent / "discovery-deepseek-batch-01"
PROFILE = json.loads((HERE / "profile.json").read_bytes())


def pinned(path, digest):
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError("historical input mismatch: " + path.name)
    return path


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


legacy = load_module("batch01", pinned(PRIOR / "launcher/deepseek/batch.py",
                     "570cb6cf247f323be8b3a87d46548657ddb04c46d05f1ee7e7190874d92f261c"))
archive = load_module("batch01_replay", pinned(PRIOR / "replay.py",
                      "476a58b271353618d340c09175c11e98ab2cddd7645ff9e3ed1a89213ee68080"))
FREEZE = json.loads(pinned(PRIOR / "freeze.json",
                    "42457ebfc4a2f8e102996832941445545504355b41e4b4ed25397b64142b050a").read_bytes())
CASES = {case["case"]: case for case in FREEZE["cases_in_order"]}
require, Stop = legacy.require, legacy.Stop
TOOLS = set(FREEZE["tools"].split(","))
HOST = dict(legacy.HOST, mcp_servers=[])
OUTPUT = Path.home() / PROFILE["one_shot_evidence_directory_under_user_home"]


def recipe_hashes():
    paths = {"launcher_sha256": "run_batch.py", "collector_sha256": "capture.py", "profile_sha256": "profile.json"}
    return {field: hashlib.sha256((HERE / name).read_bytes()).hexdigest() for field, name in paths.items()}


def compact(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def base_environment():
    # Preserve the operator's normal shell and HOME. Claude-specific state goes to CLAUDE_CONFIG_DIR.
    keys = ("PATH", "HOME", "USER", "LOGNAME", "SHELL", "TMPDIR", "LANG", "LC_ALL", "LC_CTYPE", "TERM")
    return {key: os.environ[key] for key in keys if key in os.environ}


def cli_metadata(args, config, cwd):
    """Local administrative commands only, without authentication or any model request."""
    env = dict(base_environment(), CLAUDE_CONFIG_DIR=str(config), DISABLE_AUTOUPDATER="1",
               CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC="1")
    home = Path.home()
    policy = ('(version 1)(allow default)(deny network*)'
              '(deny file-write* (subpath ' + json.dumps(str(home)) + '))'
              '(deny file-read* (subpath ' + json.dumps(str(home / ".claude")) + ')'
              ' (literal ' + json.dumps(str(home / ".claude.json")) + '))')
    return subprocess.run(["/usr/bin/sandbox-exec", "-p", policy, PROFILE["cli"], *args],
                          cwd=cwd, env=env, capture_output=True, text=True, timeout=15)


def inspect_personal_constraints(settings):
    # The frozen host had no permission rules or sandbox overrides. Refuse to silently remove a new one.
    require(not settings.get("permissions") and not settings.get("sandbox"),
            "personal permission or sandbox policy requires retention in the proposed profile")
    for groups in settings.get("hooks", {}).values():
        for group in groups:
            for hook in group.get("hooks", []):
                command = hook.get("command", "")
                require(hook.get("type") == "command" and isinstance(command, str)
                        and re.fullmatch(r"memoryctl hook claude [a-z0-9-]+", command),
                        "personal hook outside the memory-only isolation scope")


def provider_environment():
    home = Path.home()
    user_settings = home / ".claude/settings.json"
    inspect_personal_constraints(json.loads(user_settings.read_bytes()) if user_settings.is_file() else {})
    binary = Path(PROFILE["cli"])
    require(Path(shutil.which("claude") or "/").resolve() == binary.resolve(), "CLI path drift")
    with binary.open("rb") as handle:
        require(hashlib.file_digest(handle, "sha256").hexdigest() == PROFILE["binary_sha256"] == legacy.CLI_DIGEST,
                "CLI build drift")
    require(PROFILE["model"] == legacy.MODEL and PROFILE["endpoint"] == legacy.ROUTE, "provider profile drift")
    require(PROFILE["input_revision"] == FREEZE["input_revision"] and tuple(CASES) == legacy.ORDER, "case freeze drift")
    managed = Path("/Library/Application Support/ClaudeCode")
    sources = [managed / name for name in ("managed-settings.json", "managed-settings.d", "managed-mcp.json",
                                           "CLAUDE.md", ".claude/rules", ".claude/skills", ".claude/agents")]
    sources.extend((Path("/Library/Managed Preferences/com.anthropic.claudecode.plist"),
                    home / "Library/Managed Preferences/com.anthropic.claudecode.plist"))
    require(not any(p.exists() or p.is_symlink() for p in sources), "new managed policy or instruction source")
    with tempfile.TemporaryDirectory(prefix="aep-cli-version-") as tmp:
        version = cli_metadata(["--version"], tmp, tmp)
        require(version.returncode == 0, f"offline CLI metadata unavailable (exit {version.returncode})")
        require(version.stdout.strip() == FREEZE["profile"]["version"], "CLI version drift")
    with (home / ".codex/config.toml").open("rb") as stream:
        source = tomllib.load(stream)["shell_environment_policy"]["set"]
    with sqlite3.connect((home / ".cc-switch/cc-switch.db").as_uri() + "?mode=ro", uri=True) as db:
        db.execute("PRAGMA query_only=ON")
        saved = db.execute("SELECT settings_config FROM providers WHERE app_type='claude' AND name='DeepSeek'").fetchall()
        proxy = db.execute("SELECT proxy_enabled,enabled,auto_failover_enabled,live_takeover_active "
                           "FROM proxy_config WHERE app_type='claude'").fetchall()
    require(len(saved) == 1 and proxy == [(0, 0, 0, 0)], "provider reference/proxy drift")
    reference = json.loads(saved[0][0])["env"]
    require(all(source.get(k) == reference.get(k) for k in legacy.KEYS), "inconsistent DeepSeek sources")
    env = legacy.make_environment(source, base_environment())
    env.update(PROFILE["flag_settings"]["env"])
    return env


def launch_argv(native, prompt, work):
    argv = native.build_argv("claude", prompt, work, legacy.CLI_BUDGET)
    argv[0] = PROFILE["cli"]
    return argv + ["--model", PROFILE["model"], "--permission-mode", PROFILE["permission_mode"],
                   "--setting-sources", ",".join(PROFILE["setting_sources"]),
                   "--mcp-config", compact(PROFILE["mcp_config"]), "--strict-mcp-config",
                   "--settings", compact(PROFILE["flag_settings"])]


def project_sources(work, root):
    # The frozen fixture has no local settings, plug-ins, hooks or project MCP. Its CLAUDE.md stays in place.
    found = []
    for parent in reversed((work, *work.parents)):
        for name in (".claude", ".mcp.json", "CLAUDE.local.md"):
            entry = parent / name
            require(not (entry.exists() or entry.is_symlink()), "additional project/ancestor source: " + str(entry))
        entry = parent / "CLAUDE.md"
        if entry.exists() or entry.is_symlink():
            require(entry.is_file() and not entry.is_symlink() and root in entry.parents,
                    "unfrozen ancestor CLAUDE.md: " + str(entry))
            found.append(entry.relative_to(root).as_posix())
    return found


class IsolatedReceipt(legacy.Receipt):
    def observe(self, line):
        super().observe(line)
        event = json.loads(line)
        kind, tag = event.get("type"), event.get("subtype", "")
        if kind == "system":
            require(isinstance(tag, str), "malformed system event subtype")
            require(not tag.startswith("hook_"), "hook appeared in a fixture with no hooks")
            if tag == "init":
                require(set(event["tools"]) == TOOLS, "unexpected tool in isolated init")
                for key in ("skills", "slash_commands", "agents"):
                    names = event.get(key)
                    require(isinstance(names, list) and all(isinstance(n, str) for n in names),
                            "missing components in isolated init: " + key)
                    require(not set(names).intersection(PROFILE["excluded_personal_skills"]),
                            "personal memory component in isolated init: " + key)
        if kind == "assistant":
            for item in event["message"].get("content", []):
                if item.get("type") == "tool_use":
                    require(item.get("name") in TOOLS, "tool outside isolated four-tool profile")


def process_identity(case_dir, known_starts=None, row=None):
    # All three sources originate at successful Popen. An ENTERED row is only a reservation.
    identity = (known_starts or {}).get(case_dir.name) or (row or {}).get("process")
    if identity is None:
        for name in ("process-start.json", "process-exit.json"):
            path = case_dir / name
            if path.is_file():
                identity = json.loads(path.read_bytes())
                break
    if identity is not None:
        return {"pid": identity["pid"], "session_id": identity["session_id"]}
    return None


def save_ledger(destination, ledger, known_starts=None):
    # A real start receipt survives a malformed first event or failure before a case outcome can be written.
    cases = dict(ledger["cases"])
    count = 0
    accrued = 0
    for name, row in cases.items():
        case_dir = destination / name
        started = process_identity(case_dir, known_starts, row)
        count += int(started is not None)
        receipt = row.get("receipt")
        if row["status"] == "ENTERED" and ledger["status"] == "STOPPED":
            end_path = case_dir / "process-exit.json"
            end = json.loads(end_path.read_bytes()) if end_path.is_file() else {}
            receipt = end.get("receipt")
            cases[name] = {"status": "STOPPED", "native": None, "stop": ledger["reason"],
                           "expected": CASES[name]["expected_classification"], "receipt": receipt,
                           "session_id": started["session_id"] if started else None,
                           "probe_process_confirmed": started is not None}
        if started:
            cases[name] = dict(cases[name], process=started, probe_process_confirmed=True)
        if receipt:
            accrued += receipt["charges_based_on_received_tokens"]["all_miss_peak_nano_usd"]
    legacy.save(destination / "batch.json", dict(ledger, profile=PROFILE["id"], cases=cases,
                confirmed_claude_probe_processes=count, accounted_nano_usd=accrued))


def refresh_started_ledger(case_dir, known_starts=None):
    ledger = case_dir.parent / "batch.json"
    if ledger.is_file():
        save_ledger(case_dir.parent, json.loads(ledger.read_bytes()), known_starts)


def evaluate_case(native, name, env, previous=None, output=None, known_starts=None):
    expected = CASES[name]
    case = native.CASES[name]
    with tempfile.TemporaryDirectory(prefix="aep-isolated-discovery-") as tmp:
        scratch = Path(tmp).resolve()
        root, config = scratch / "repo", scratch / "claude-config"
        config.mkdir(mode=0o700)
        if case.nested:
            root.mkdir()
        else:
            shutil.copytree(native.FIXTURE, root)
        case.transform(root)
        work = (root / case.cwd).resolve()
        pre, texts = native.manifest(root), native._file_texts(root)
        extra = native.required_adr_reads(texts.get("PROJECT_SPEC.md", ""), pre)
        prompt = native._manual_onboarding_prompt() if case.manual else case.prompt
        planned = {"case": name, "case_note": case.note, "startup_directory": case.cwd, "prompt": prompt,
                   "manual_fallback": case.manual, "expected_classification": "OBSERVE" if case.expect_result is None else "PASS",
                   "required_extra_reads": list(extra), "pre_run_manifest": pre}
        require(planned == expected, "frozen fixture, prompt or expectation drift: " + name)
        child = dict(env, CLAUDE_CONFIG_DIR=str(config))
        argv = launch_argv(native, prompt, work)
        session = argv[argv.index("--session-id") + 1]
        profile = {**recipe_hashes(), "id": PROFILE["id"], "endpoint": legacy.ROUTE, "requested_model": legacy.MODEL,
                   "version": FREEZE["profile"]["version"], "binary_sha256": legacy.CLI_DIGEST,
                   "provider_lock_in_child": True, "credential_source": "~/.codex/config.toml [shell_environment_policy.set]",
                   "settings_sources": PROFILE["setting_sources"], "strict_mcp_config": PROFILE["mcp_config"],
                   "empty_config_dir_at_start": not any(config.iterdir()), "claude_config_dir": str(config),
                   "eligible_repository_instruction_files": project_sources(work, root)}
        require(profile["empty_config_dir_at_start"], "nonempty private configuration")
        if output is None:
            return {**planned, "status": "NOT_RUN", "eligible_repository_instruction_files": profile["eligible_repository_instruction_files"],
                    "argv": ["<fresh-uuid>" if arg == session else arg for arg in argv]}
        output.mkdir(exist_ok=False)
        record = dict(planned, schema="aep-discovery-probe/v18", source_commit=FREEZE["input_revision"],
                      evaluator_sha256=FREEZE["evaluator"]["sha256"], harness="claude", harness_version=profile["version"],
                      workspace_root=str(root), profile=profile, argv=argv, session_id=session, run_id=1,
                      bounds=FREEZE["limits"], utc_start=legacy.now())
        legacy.no_credential_value_in(record, (child[legacy.common.TOKEN],))
        legacy.save(output / "launch.json", record)
        legacy.save(output / "pre-contents.json", texts)
        receipt = IsolatedReceipt(session, work, previous, HOST)
        if known_starts is None:
            known_starts = {}
        def on_started(identity):
            known_starts[name] = identity
            refresh_started_ledger(output, known_starts)

        code, stop = None, None
        try:
            code, stop = capture(argv, child, work, output, receipt, save=legacy.save, now=legacy.now,
                                 stop_type=Stop, seconds=legacy.TIME_PER_CASE, on_started=on_started)
        except (Stop, OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
            stop = str(exc) if isinstance(exc, Stop) else "capture stopped: " + type(exc).__name__
        lines = (output / "stdout.jsonl").read_bytes().decode("utf8", "replace").splitlines()
        post = native.manifest(root)
        diff = native.manifest_diff(pre, post)
        changed = native._record_contents(root, post, pre)
        legacy.save(output / "post-state.json", {"manifest": post, "diff": diff, "changed_records": changed})
        for path in diff["added"] + diff["changed"]:
            src = root / path
            if src.is_symlink() or root not in src.resolve().parents:
                stop = stop or "linked changed file"
                continue
            target = output / "after" / path
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, target)
        record.update(utc_end=legacy.now(), exit_code=code, raw_stdout_lines=lines, stdout_line_count=len(lines),
                      stderr_tail=(output / "stderr.log").read_bytes()[-2000:].decode("utf8", "replace"),
                      post_run_manifest=post, post_record_contents=changed, profile_receipts=receipt.summary())
        try:
            trace = native.extract_claude_events(lines)
            evaluation = native.classify(case, pre, post, trace["tool_events"], code, trace["result"], "claude",
                                         post_contents=changed, extra_required_reads=extra, pre_contents=texts,
                                         workspace_root=str(root))
            record.update(tool_events=trace["tool_events"], session_result=trace["result"], model=trace["model"], evaluation=evaluation)
        except (ValueError, TypeError, KeyError, AttributeError, IndexError) as exc:
            stop = stop or "unreadable native trace: " + type(exc).__name__
            record["evaluation"] = {"classification": "UNVERIFIED", "reason": stop}
        verdict = record["evaluation"]["classification"]
        outcome = {"status": "STOPPED" if stop else verdict, "native": verdict, "expected": planned["expected_classification"],
                   "stop": stop, "receipt": receipt.summary(), "session_id": session,
                   "probe_process_confirmed": process_identity(output, known_starts) is not None}
        record["profile_or_capture_stop"] = stop
        native._write_record(record, "claude", case, 1, output)
        legacy.save(output / "outcome.json", outcome)
        return outcome


def handle_stop_signal(signum, frame):
    if signum == signal.SIGALRM:
        raise Stop("batch wall clock expired")
    raise Stop("batch interrupted by " + signal.Signals(signum).name)


def install_stop_signals():
    for sig in (signal.SIGTERM, signal.SIGHUP, signal.SIGINT, signal.SIGALRM):
        signal.signal(sig, handle_stop_signal)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--plan", action="store_true", help="offline only, the default")
    action.add_argument("--execute", action="store_true", help="one separately authorized serial batch")
    args = parser.parse_args()
    os.umask(0o077)
    deadline = time.monotonic() + legacy.BATCH_SECONDS
    known_starts = {}

    if args.execute:
        OUTPUT.mkdir(parents=True, exist_ok=False)
        save_ledger(OUTPUT, {"status": "LOCAL_PREFLIGHT", "entered_cases": 0, "codex_probe_sessions": 0,
                             "cases": {name: {"status": "NOT_RUN"} for name in CASES}})
        install_stop_signals()
        signal.setitimer(signal.ITIMER_REAL, max(0.001, deadline - time.monotonic()))
    try:
        if args.execute:
            inspected = json.loads((HERE / "offline-checks.json").read_bytes())
            require(all(inspected.get(k) == v for k, v in recipe_hashes().items()), "launch recipe differs from offline checks")
        env = provider_environment()
        with tempfile.TemporaryDirectory(prefix="aep-frozen-v18-") as stage:
            native = archive.load_native(FREEZE, Path(stage).resolve())
            plans = [evaluate_case(native, name, env) for name in legacy.ORDER]
            if not args.execute:
                print(json.dumps({"profile": PROFILE, "limits": FREEZE["limits"], "minimum_remaining_estimated_usd": "1.00",
                                  "cases": plans, "tested_sessions": 0}, ensure_ascii=False, indent=2))
                return 0
            legacy.save(OUTPUT / "plan.json", {"profile": PROFILE, "recipe": recipe_hashes(),
                            "launch_checkout": archive.git("rev-parse", "HEAD").decode().strip(), "limits": FREEZE["limits"], "cases": plans})
            legacy.save(OUTPUT / "public-tariff.json", legacy.public_tariff())
            ledger = legacy.serial(lambda name, prev: evaluate_case(native, name, env, prev, OUTPUT / name, known_starts),
                                   lambda row: save_ledger(OUTPUT, row, known_starts), deadline)
            print(compact({"status": ledger["status"], "entered_cases": ledger["entered_cases"], "evidence": str(OUTPUT)}))
            return int(ledger["status"] == "STOPPED")
    except (Exception, KeyboardInterrupt) as exc:
        if args.execute:
            stopped = {"status": "STOPPED", "ended": legacy.now(),
                       "reason": str(exc) if isinstance(exc, Stop) else type(exc).__name__}
            save_ledger(OUTPUT, dict(json.loads((OUTPUT / "batch.json").read_bytes()), **stopped), known_starts)
            legacy.save(OUTPUT / "stop.json", stopped)
        raise
    finally:
        if args.execute:
            signal.setitimer(signal.ITIMER_REAL, 0)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except FileExistsError:
        sys.exit("STOP: output already exists")
    except (Exception, KeyboardInterrupt) as error:
        sys.exit("STOP: " + (str(error) if isinstance(error, Stop) else type(error).__name__))

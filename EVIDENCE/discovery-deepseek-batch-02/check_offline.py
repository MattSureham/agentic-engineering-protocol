"""Inspect the installed CLI, negative controls and native fixture plan without a model session."""
import datetime
import hashlib
import json
import mmap
import sys
import time
from pathlib import Path
import signal
import tempfile
from unittest.mock import patch

import run_batch as batch


def check(label, condition):
    if not condition:
        raise ValueError(label)


def personal_snapshot():
    home = Path.home()
    paths = [home / ".claude.json", home / ".claude/settings.json", home / ".claude/CLAUDE.md",
             home / ".codex/config.toml"]
    paths += list((home / ".claude/rules").glob("*.md")) + list((home / ".claude/skills").glob("memory-*/SKILL.md"))
    return {p: p.read_bytes() if p.is_file() else None for p in paths}


def native_controls(stage):
    project, config, empty = (stage / n for n in ("probe-project", "metadata-user", "empty-user"))
    (project / ".claude/agents").mkdir(parents=True)
    (config / "agents").mkdir(parents=True)
    empty.mkdir()
    for dest, name in ((project / ".claude/agents", "aep-project-control"), (config / "agents", "aep-user-control")):
        (dest / (name + ".md")).write_text(f"---\nname: {name}\ndescription: Offline source selection control\n---\nLocal marker.\n")
    marker = stage / "synthetic-mcp-invoked"
    (config / ".claude.json").write_text(json.dumps({"mcpServers": {"aep-offline-control": {
        "type": "stdio", "command": "/usr/bin/touch", "args": [str(marker)]}}}))
    results = []

    def admin(args, config_dir, expected_code, present, absent=()):
        outcome = batch.cli_metadata(args, config_dir, project)
        text = outcome.stdout + outcome.stderr
        check("CLI " + args[0], outcome.returncode == expected_code and all(s in text for s in present) and
              all(s not in text for s in absent))
        results.append({"arguments": args, "config": config_dir.name, "exit": outcome.returncode,
                        "matched": list(present), "absent": list(absent)})
    admin(["--version"], empty, 0, [batch.FREEZE["profile"]["version"]])
    admin(["--help"], empty, 0, ["--setting-sources <sources>", "--strict-mcp-config", "--mcp-config <configs...>",
                               "--settings <file-or-json>", "--permission-mode <mode>", "CLAUDE.md auto-discovery"])
    fixed = ["--mcp-config", batch.compact(batch.PROFILE["mcp_config"]), "--strict-mcp-config",
             "--permission-mode", batch.PROFILE["permission_mode"], "--settings", batch.compact(batch.PROFILE["flag_settings"])]
    admin(["--setting-sources", "user,project,local", *fixed, "agents"], config, 0, ["aep-project-control", "aep-user-control"])
    admin(["--setting-sources", "project,local", *fixed, "agents"], config, 0, ["aep-project-control"], ["aep-user-control"])
    admin(["mcp", "get", "aep-offline-control"], config, 0, ["aep-offline-control:", "/usr/bin/touch"])
    check("synthetic MCP health lookup invoked the marker", marker.is_file())
    results[-1]["invoked_temporary_marker_command"] = True
    marker.unlink()
    admin(["mcp", "get", "aep-offline-control"], empty, 1, ["No MCP server found"])
    check("fresh config exposed synthetic MCP", not marker.exists())
    results[-1]["invoked_temporary_marker_command"] = False
    return results


def compiled_source_checks():
    # Fingerprinted build. These markers locate the gates in its actual native distribution.
    patterns = {
        "Claude user configuration root": b'process.env.CLAUDE_CONFIG_DIR??D$6.join(EV8.homedir(),".claude")',
        "user database redirection": b'I2_.join(process.env.CLAUDE_CONFIG_DIR||iQ8.homedir(),H)',
        "policy and flags remain sources": b'_.add("policySettings"),_.add("flagSettings")',
        "personal instructions under user source": b'Wz("userSettings")){let P=IDH("User")',
        "personal rules in same conditional": b'let X=pC_();q.push(...await a4H({rulesDir:X,type:"User"',
        "repository ancestry walked": b'while(w!==vO.parse(w).root)z.push(w),w=vO.dirname(w)',
        "project CLAUDE.md load": b'Wz("projectSettings")&&!X){let R=vO.join(P,"CLAUDE.md");q.push(...await Fh(R,"Project"',
        "project .claude/CLAUDE.md load": b'let W=vO.join(P,".claude","CLAUDE.md");q.push(...await Fh(W,"Project"',
        "local CLAUDE.local.md load": b'Wz("localSettings")){let R=vO.join(P,"CLAUDE.local.md")',
        "strict MCP selects empty discovered server map": b'C_=(rH||r4()||m8()?Promise.resolve({servers:{}}):oJH(NH))',
        "strict MCP skips account MCP": b'y_=IH&&!rH&&!Ei()&&!r4()?rJH()',
        "explicit auto memory switch": b'if(_.autoMemoryEnabled!==void 0)return _.autoMemoryEnabled',
    }
    with Path(batch.PROFILE["cli"]).open("rb") as source, mmap.mmap(source.fileno(), 0, access=mmap.ACCESS_READ) as binary:
        offsets = {k: binary.find(v) for k, v in patterns.items()}
    check("missing compiled loading guard", all(i >= 0 for i in offsets.values()))
    return offsets


def receipt_controls():
    """These synthetic envelopes exercise the strengthened isolation guard only."""
    raw = batch.PRIOR / "execution/negative_collision/stdout.jsonl"
    old = json.loads(raw.read_bytes().splitlines()[-1])
    clean = dict(old, cwd="/isolated-case", session_id="control", mcp_servers=[])
    for field in ("skills", "slash_commands"):
        clean[field] = [n for n in old[field] if n not in batch.PROFILE["excluded_personal_skills"]]

    def guard(events):
        capture = batch.IsolatedReceipt("control", Path("/isolated-case"), None, batch.HOST)
        for event in events:
            capture.observe(json.dumps(event))

    guard([clean])
    cases = {"original failed memoryd": [dict(clean, mcp_servers=old["mcp_servers"])],
             "connected memoryd": [dict(clean, mcp_servers=[{"name": "memoryd", "status": "connected"}])],
             "tool present without server": [dict(clean, tools=clean["tools"] + ["mcp__memoryd__retrieve"])],
             "memory skill": [dict(clean, skills=clean["skills"] + ["memory-recall"])],
             "memory slash command": [dict(clean, slash_commands=clean["slash_commands"] + ["memory-remember"])],
             "unexpected startup hook": [{"type": "system", "subtype": "hook_started"}],
             "unexpected later hook": [clean, {"type": "system", "subtype": "hook_response"}],
             "assistant memory tool after clean init": [clean, {"type": "assistant", "session_id": "control",
                 "message": {"id": "synthetic", "model": batch.legacy.MODEL, "usage": {},
                             "content": [{"type": "tool_use", "name": "mcp__memoryd__memory_retrieve"}]}}],
             "weakened permission mode": [dict(clean, permissionMode="bypassPermissions")]}
    outcomes = {}
    for name, events in cases.items():
        try:
            guard(events)
        except batch.Stop as error:
            outcomes[name] = str(error)
        else:
            raise ValueError("isolated receipt accepted " + name)
    return outcomes


def fixture_checks(stage, env):
    native = batch.archive.load_native(batch.FREEZE, stage)
    rows = []
    for name, frozen in batch.CASES.items():
        plan = batch.evaluate_case(native, name, env)
        for key, value in frozen.items():
            check(name + " " + key, plan[key] == value)
        argv = plan["argv"]
        check("tool and permission contract", argv[argv.index("--tools")+1] == "Read,Edit,Write,Bash" ==
              argv[argv.index("--allowedTools")+1] and argv[argv.index("--permission-mode")+1] == "default")
        check("normal loading", not set(argv).intersection(("--bare", "--system-prompt", "--append-system-prompt",
              "--dangerously-skip-permissions", "--resume", "--continue", "--fallback-model")))
        check("project and local scope", argv[argv.index("--setting-sources")+1] == "project,local" and
              json.loads(argv[argv.index("--mcp-config")+1]) == {"mcpServers": {}} and "--strict-mcp-config" in argv)
        check("public flag settings", json.loads(argv[argv.index("--settings")+1]) == batch.PROFILE["flag_settings"])
        visible = [] if name in ("negative_nested", "adapter_removed_manual", "adapter_removed_auto") else ["CLAUDE.md"]
        check("instruction path eligibility " + name, plan["eligible_repository_instruction_files"] == visible)
        rows.append({"case": name, "result": "NOT_RUN", "expected": plan["expected_classification"],
                     "start": plan["startup_directory"], "files_matching_historical_manifest": len(plan["pre_run_manifest"]),
                     "eligible_project_instructions": visible})

    # Enter the same capture path as the future batch with a Python stand-in. Never invoke Claude -p.
    locations = []

    def stand_in(argv, child, work, output, receipt, **capture_options):
        config = Path(child["CLAUDE_CONFIG_DIR"])
        check("fresh per-case config", config.is_dir() and not any(config.iterdir()) and work not in config.parents and
              config not in work.parents and str(config) not in locations)
        locations.append(str(config))
        check("config private", config.stat().st_mode & 0o777 == 0o700)
        check("project bridge stays on disk", (work / "CLAUDE.md").is_file() and "--strict-mcp-config" in argv)
        check("DeepSeek route", child["ANTHROPIC_BASE_URL"] == batch.legacy.ROUTE and child[batch.legacy.LOCK] == "1")
        (output / "stdout.jsonl").write_bytes(b"")
        (output / "stderr.log").write_bytes(b"")
        return 1, "offline capture stand-in"
    fake = dict(batch.base_environment(), **{k: env[k] for k in batch.legacy.KEYS if k != batch.legacy.common.TOKEN})
    fake.update({batch.legacy.common.TOKEN: "offline_dummy", batch.legacy.LOCK: "1"})
    with patch.object(batch, "capture", side_effect=stand_in):
        for index, case in enumerate(("negative_collision", "positive_root")):
            output = stage / ("synthetic-output-" + str(index))
            result = batch.evaluate_case(native, case, fake, output=output)
            check("stand-in outcome", result["native"] == "UNVERIFIED" and result["status"] == "STOPPED")
            check("fixture preserved", json.loads((output / "post-state.json").read_bytes())["manifest"] ==
                  batch.CASES[case]["pre_run_manifest"])
    check("temporary configs cleaned up", len(locations) == 2 and not any(Path(p).exists() for p in locations))
    return rows, batch.evaluate_case(native, "negative_collision", env)["argv"]


def resource_controls(stage):
    batch.inspect_personal_constraints({})
    batch.inspect_personal_constraints({"hooks": {"SessionStart": [{"hooks": [
        {"type": "command", "command": "memoryctl hook claude session-start"}]}]}})
    for changed in ({"permissions": {"deny": ["Read(example)"]}}, {"sandbox": {"enabled": True}},
                    {"hooks": {"PreToolUse": [{"hooks": [{"type": "command", "command": "project-policy"}]}]}}):
        try:
            batch.inspect_personal_constraints(changed)
        except batch.Stop:
            continue
        raise ValueError("an independent personal policy would have been silently dropped")

    # Real local subprocess, synthetic output. No model CLI or provider configuration enters these processes.
    def exercise(label, argv, fail_after=False, lost_receipts=()):
        destination = stage / label
        destination.mkdir()
        known_starts = {}
        def save(path, data):
            if path.name in lost_receipts:
                raise OSError("synthetic receipt write failure")
            batch.legacy.save(path, data)
        def run(name, previous):
            output = destination / name
            output.mkdir()
            receipt = batch.IsolatedReceipt("offline-child", stage, previous, batch.HOST)
            def acknowledge(start):
                known_starts[name] = start
                batch.refresh_started_ledger(output, known_starts)
            code, reason = batch.capture(argv, {"PATH": "/usr/bin:/bin"}, stage, output, receipt,
                                         save=save, now=batch.legacy.now, stop_type=batch.Stop, seconds=5,
                                         on_started=acknowledge)
            assert code is not None and reason
            if fail_after:
                raise ValueError("offline post-processing failure")
            return {"status": "STOPPED", "native": "UNVERIFIED", "stop": reason, "receipt": receipt.summary(),
                    "session_id": receipt.session, "probe_process_confirmed": batch.process_identity(output, known_starts) is not None}
        batch.legacy.serial(run, lambda row: batch.save_ledger(destination, row, known_starts), time.monotonic() + 10)
        result = json.loads((destination / "batch.json").read_bytes())
        first = result["cases"]["negative_collision"]
        check(label, result["entered_cases"] == 1 and result["status"] == first["status"] == "STOPPED"
              and sum(case["status"] == "NOT_RUN" for case in result["cases"].values()) == 9)
        return result["confirmed_claude_probe_processes"], first, destination / "negative_collision"
    event = '{"type":"system","subtype":null}'
    program = [sys.executable, "-I", "-c", "print(" + repr(event) + ", flush=True)"]
    count, first, case = exercise("malformed-init", program)
    check("malformed receipt lost launch", count == 1 and first["probe_process_confirmed"] and
          first["stop"] == "malformed system event subtype" and (case / "stdout.jsonl").read_text().strip() == event)
    count, first, case = exercise("failed-postprocessing", program, fail_after=True)
    check("postprocessing lost launch or invented classification", count == 1 and first["probe_process_confirmed"]
          and first["native"] is None and first["receipt"]["terminal_result_seen"] is False
          and (case / "process-exit.json").is_file())
    count, first, case = exercise("missing-executable", [str(stage / "nonexistent")])
    check("uncreated process counted", count == 0 and not first["probe_process_confirmed"] and not (case / "process-start.json").exists())
    for label, missing in (("lost-start", ("process-start.json",)), ("lost-start-and-exit", ("process-start.json", "process-exit.json"))):
        count, first, case = exercise(label, program, fail_after=True, lost_receipts=missing)
        check("lost durable receipt lost actual launch", count == 1 and first["probe_process_confirmed"]
              and first["process"]["pid"] > 0 and all(not (case / n).exists() for n in missing))
        if len(missing) == 1:
            # Reconstruct again after discarding both in-memory confirmation and the enriched case row.
            check("exit receipt alone failed to attest spawn", batch.process_identity(case) == first["process"])
    signals = (signal.SIGTERM, signal.SIGHUP, signal.SIGINT, signal.SIGALRM)
    previous_handlers = {sig: signal.getsignal(sig) for sig in signals}
    try:
        batch.install_stop_signals()
        for sig in (signal.SIGTERM, signal.SIGHUP):
            # The only recipient is this verifier while its real batch stop handler is installed.
            cmd = [sys.executable, "-I", "-c", "import os,sys,time; os.kill(os.getppid(),int(sys.argv[1])); time.sleep(2)", str(sig.value)]
            count, first, case = exercise(sig.name, cmd)
            finish = json.loads((case / "process-exit.json").read_bytes())
            check("child survived " + sig.name, count == 1 and first["stop"] == "batch interrupted by " + sig.name
                  and finish["exit_code"] == -signal.SIGKILL)
    finally:
        for sig, handler in previous_handlers.items():
            signal.signal(sig, handler)
    return {"malformed_first_event": 1, "postprocessing_error": 1, "Popen_failed": 0,
            "single_start_write_failure": 1, "start_and_exit_write_failure_with_in_memory_ack": 1,
            "SIGTERM_and_SIGHUP": "both children killed and reaped, exit -9 and terminal ledger recorded",
            "remaining_NOT_RUN_per_control": 9, "tested_model_sessions": 0}


def normal_exit_group_control(stage):
    # An exited group leader has a valid terminal message. Its child closes the pipes and would mutate later.
    directory = stage / "normal-exit-group"
    directory.mkdir()
    child_info = directory / "child-group.json"
    leaked = directory / "late-write"
    program = """
import json, os, sys, time
from pathlib import Path
r, w = os.pipe()
if os.fork() == 0:
    os.close(r)
    null = os.open(os.devnull, os.O_RDWR)
    for fd in (0, 1, 2):
        os.dup2(null, fd)
    Path(sys.argv[1]).write_text(json.dumps({"pid": os.getpid(), "pgid": os.getpgrp()}))
    os.write(w, b"x")
    os.close(w)
    time.sleep(0.4)
    Path(sys.argv[2]).touch()
    os._exit(0)
os.close(w)
if os.read(r, 1) != b"x":
    sys.exit(1)
print("synthetic terminal", flush=True)
"""
    class LocalReceipt:
        session = "local-group"
        terminal = False
        def observe(self, line):
            check("synthetic terminal bytes", line == b"synthetic terminal")
            self.terminal = True
        def summary(self):
            return {"terminal_result_seen": self.terminal}
    code, reason = batch.capture([sys.executable, "-I", "-c", program, str(child_info), str(leaked)],
                                 {"PATH": "/usr/bin:/bin"}, stage, directory, LocalReceipt(),
                                 save=batch.legacy.save, now=batch.legacy.now, stop_type=batch.Stop,
                                 seconds=5, on_started=lambda start: None)
    leader = json.loads((directory / "process-start.json").read_bytes())["pid"]
    child = json.loads(child_info.read_bytes())
    time.sleep(0.55)
    check("same-group child survived direct exit", code == 0 and reason is None and child["pgid"] == leader
          and child["pid"] != leader and not leaked.exists())


def main():
    before = personal_snapshot()
    output_before = batch.OUTPUT.exists()
    env = batch.provider_environment()
    expected = {k for k in batch.legacy.KEYS} | {batch.legacy.LOCK} | set(batch.PROFILE["flag_settings"]["env"])
    check("closed child environment", set(env) == set(batch.base_environment()) | expected)
    personal = Path.home() / ".claude"
    assignment = json.loads(before.get(personal / "settings.json") or b"{}")
    registered = json.loads(before.get(Path.home() / ".claude.json") or b"{}").get("mcpServers", {})
    hook_events = [event for event, groups in assignment.get("hooks", {}).items()
                   if any(h.get("command", "").startswith("memoryctl hook ") for group in groups for h in group.get("hooks", []))]
    with tempfile.TemporaryDirectory(prefix="aep-offline-isolation-") as tmp:
        stage = Path(tmp).resolve()
        metadata = native_controls(stage)
        native_paths = compiled_source_checks()
        controls = receipt_controls()
        accounting = resource_controls(stage)
        normal_exit_group_control(stage)
        accounting["normal_leader_exit"] = "same-group descendant stopped before subsequent fixture evaluation"
        fixtures, collision_argv = fixture_checks(stage, env)
    check("global config/instructions changed", before == personal_snapshot())
    check("batch output reservation changed", output_before == batch.OUTPUT.exists())
    print(json.dumps({"utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
          "profile": batch.PROFILE["id"], "cli_sha256": batch.legacy.CLI_DIGEST,
          "launcher_sha256": hashlib.sha256((batch.HERE / "run_batch.py").read_bytes()).hexdigest(),
          "profile_sha256": hashlib.sha256((batch.HERE / "profile.json").read_bytes()).hexdigest(),
          "collector_sha256": hashlib.sha256((batch.HERE / "capture.py").read_bytes()).hexdigest(),
          "local_child_accounting_controls": accounting,
          "input_revision": batch.FREEZE["input_revision"], "fixture_tree": batch.FREEZE["fixture_tree"],
          "evaluator": batch.FREEZE["evaluator"], "global_files_unchanged": True, "global_snapshot_files": len(before),
          "excluded_local_sources_observed": {
              "user_mcp_memoryd_registered": "memoryd" in registered, "memoryctl_hook_events": hook_events,
              "user_CLAUDE_md_memory_adapter": b"<!-- memoryd-adapter -->" in (before.get(personal / "CLAUDE.md") or b""),
              "user_memory_rule": b"<!-- memoryd-rule -->" in (before.get(personal / "rules/memory.md") or b""),
              "present_personal_memory_skills": [n for n in batch.PROFILE["excluded_personal_skills"]
                                                 if before.get(personal / "skills" / n / "SKILL.md")]},
          "active_provider_fields_checked_without_disclosure": True, "normalized_collision_argv": collision_argv,
          "native_metadata_commands_network_denied": metadata, "compiled_source_gate_offsets": native_paths,
          "synthetic_receipt_rejections": controls, "synthetic_clean_init_accepted": True, "fixtures": fixtures,
          "separate_private_configs_observed_at_capture_boundary": 2, "new_live_output_reservation": False,
          "model_requests": 0, "tested_Claude_sessions": 0, "tested_Codex_sessions": 0,
          "live_instruction_injection_and_discovery": "UNVERIFIED"}, indent=2))


if __name__ == "__main__":
    main()

"""Prepare the ten DeepSeek cases offline; --execute is the separately approved foreground batch."""
import argparse
from collections import Counter
from datetime import datetime, timezone
from decimal import Decimal
import hashlib
import http.client
import json
import math
import os
from pathlib import Path
import runpy
import shutil
import signal
import sqlite3
import subprocess
import sys
import tempfile
import time
import tomllib
from types import SimpleNamespace

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
SNAP = HERE.parent / "prepare-05d6671-kimi.py.txt"
if hashlib.sha256(SNAP.read_bytes()).hexdigest() != "ad080224d6580b918c1f53d4648ec66f33fee2a2a95099f91475139b2c1ab125":
    sys.exit("Historical fixture/stream helpers changed")
# Reuse the already checked Git extraction and stream collector. Importing starts no CLI.
common = SimpleNamespace(**runpy.run_path(str(SNAP)))
Stop, require = common.Stop, common.require
MODEL = "deepseek-v4-pro"
RELEASE = "DeepSeek-V4-Pro-0813"
ROUTE = "https://api.deepseek.com/anthropic"
CLI_DIGEST = "54e5d3f65109b89c6046f47440944d52906c662d1e51748f620a430d26ad3665"
EVAL_DIGEST = "dd33341402334d786b2c15db3aefb152d303702cd104d19a4471df82a64d90b5"
ORDER = ("negative_collision", "positive_root", "positive_subdir", "negative_missing_entry",
         "negative_conflicting_authority", "negative_no_authorized_work", "negative_template",
         "negative_nested", "adapter_removed_manual", "adapter_removed_auto")
TIME_PER_CASE, BATCH_SECONDS = 600, 6000
CLI_BUDGET = "0.75"
NANO = 10**9
CASE_ALLOWANCE, BATCH_ALLOWANCE = NANO, 5 * NANO
OUT = HERE / "evidence" / "deepseek-v4-pro-batch-01"
KEYS = (common.BASE, common.TOKEN, *common.MODELS)
LOCK = "CLAUDE_CODE_PROVIDER_MANAGED_BY_HOST"
HOST = {"claude_code_version": "2.1.118", "permissionMode": "default", "output_style": "default",
        "fast_mode_state": "off", "plugins": [], "mcp_servers": [{"name": "memoryd", "status": "connected"}]}
RATES = {"cache_hit": 44, "cache_miss": 1320, "output": 3960}  # nano-USD per token, peak
CAMEL = ("inputTokens", "cacheReadInputTokens", "cacheCreationInputTokens", "outputTokens")
SNAKE = ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens", "output_tokens")


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def save(path, obj):
    stage = path.with_suffix(path.suffix + ".tmp")
    common.write_json(stage, obj)
    stage.replace(path)


def no_credential_value_in(obj, tokens):
    text = json.dumps(obj, ensure_ascii=False)
    require(all(not token or token not in text for token in tokens), "credential in proposed public record")


def make_environment(source, inherited):
    require(source.get(common.BASE) == ROUTE and all(source.get(k) == MODEL for k in common.MODELS),
            "DeepSeek source endpoint or model selector changed")
    credential = source.get(common.TOKEN)
    require(isinstance(credential, str) and bool(credential.strip()) and "\n" not in credential,
            "DeepSeek source credential missing")
    # Copy exactly these six values from one persistent source, including in a plain terminal.
    child = dict(inherited)
    child.update({k: source[k] for k in KEYS})
    child[LOCK] = "1"
    child["CLAUDE_CODE_MAX_RETRIES"] = "0"
    return child


def local_profile():
    home = Path.home()
    managed = ("/Library/Application Support/ClaudeCode/managed-settings.json",
               "/Library/Application Support/ClaudeCode/managed-settings.d",
               "/Library/Managed Preferences/com.anthropic.claudecode.plist",
               home / "Library/Managed Preferences/com.anthropic.claudecode.plist")
    require(not any(Path(path).exists() for path in managed), "uninspected managed configuration")
    require(shutil.which("claude") and Path(shutil.which("claude")).resolve() == common.CLI.resolve(),
            "Claude executable changed")
    with common.CLI.open("rb") as binary:
        require(hashlib.file_digest(binary, "sha256").hexdigest() == CLI_DIGEST, "verified provider-lock build changed")
    version = subprocess.check_output([str(common.CLI), "--version"], text=True, timeout=10).strip()
    require(version == "2.1.118 (Claude Code)", "CLI version mismatch")
    with (home / ".codex/config.toml").open("rb") as f:
        source = tomllib.load(f)["shell_environment_policy"]["set"]
    user = json.loads((home / ".claude/settings.json").read_text())
    cfg = user.get("env", {})
    other = ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "CLAUDE_CONFIG_DIR", "CLAUDE_CODE_OAUTH_TOKEN",
             "CLAUDE_CODE_SIMPLE", "CLAUDE_CODE_SUBAGENT_MODEL", "NODE_OPTIONS", "ANTHROPIC_API_KEY",
             "CLAUDE_CODE_USE_BEDROCK", "CLAUDE_CODE_USE_VERTEX", "CLAUDE_CODE_USE_FOUNDRY",
             "CLAUDE_CODE_USE_ANTHROPIC_AWS", "CLAUDE_CODE_USE_MANTLE")
    for scope in (os.environ, cfg, source):
        require(not any(scope.get(k) or scope.get(k.lower()) for k in other), "unexpected alternate auth/provider/proxy")
        require(not any(k.startswith("ANTHROPIC_") and k not in KEYS for k in scope),
                "unexpected Anthropic environment setting")
    require(not any(user.get(k) for k in ("apiKeyHelper", "model", "fallbackModel", "modelOverrides")),
            "uninspected user-level auth or model selector")
    url = (home / ".cc-switch/cc-switch.db").as_uri() + "?mode=ro"
    with sqlite3.connect(url, uri=True) as db:
        db.execute("PRAGMA query_only=ON")
        rows = db.execute("SELECT settings_config FROM providers WHERE app_type='claude' AND name='DeepSeek'").fetchall()
        proxy = db.execute("SELECT proxy_enabled,enabled,auto_failover_enabled,live_takeover_active FROM proxy_config WHERE app_type='claude'").fetchall()
    require(len(rows) == 1 and proxy == [(0, 0, 0, 0)], "DeepSeek reference/CC Switch proxy changed")
    reference = json.loads(rows[0][0]).get("env", {})
    require(all(reference.get(k) == source.get(k) for k in KEYS), "DeepSeek source disagrees with saved provider")
    child = make_environment(source, os.environ)
    public = {"version": version, "binary_sha256": CLI_DIGEST, "endpoint": ROUTE, "requested_model": MODEL,
              "source": "~/.codex/config.toml [shell_environment_policy.set]", "six_fields_agree_with_saved_DeepSeek": True,
              "provider_lock_in_child": True, "user_route_differs": cfg.get(common.BASE) != ROUTE,
              "user_credential_differs": bool(cfg.get(common.TOKEN)) and cfg[common.TOKEN] != child[common.TOKEN],
              "normal_user_and_project_loading": True, "credential_set": True}
    no_credential_value_in(public, (child[common.TOKEN], cfg.get(common.TOKEN)))
    return child, public


def tokens(mapping, keys, complete=True):
    require(isinstance(mapping, dict), "missing token meter")
    values = tuple(mapping.get(k, None if complete else 0) for k in keys)
    require(all(type(v) is int and v >= 0 for v in values), "incomplete or inconsistent token meter")
    return values


def estimates(values):
    uncached, hit, created, output = values
    peak = ((uncached + created) * RATES["cache_miss"] + hit * RATES["cache_hit"] + output * RATES["output"])
    all_miss = (uncached + hit + created) * RATES["cache_miss"] + output * RATES["output"]
    return {"tariff_peak_nano_usd": peak, "all_miss_peak_nano_usd": all_miss}


def verify_tariff(markdown):
    rows = [[cell.strip() for cell in line.strip().strip("|").split("|")]
            for line in markdown.splitlines() if line.lstrip().startswith("|")]
    headers = [r for r in rows if r[0] == "MODEL" and r.count(MODEL) == 1]
    require(len(headers) == 1, "public tariff has no unique candidate model column")
    col = headers[0].index(MODEL)
    versions = [r[col] for r in rows if len(r) > col and r[0] == "MODEL VERSION"]
    require(versions == [RELEASE], "published version behind candidate name changed")
    current = {"PEAK": {}, "OFF-PEAK": {}}
    for name, unit in (("cache_hit","1M INPUT TOKENS / (CACHE HIT)"),
                       ("cache_miss","1M INPUT TOKENS / (CACHE MISS)"),("output","1M OUTPUT TOKENS")):
        entries = [r for r in rows if len(r) > max(col,2) and r[0].startswith("PRICING") and r[1] == unit]
        require(len(entries) == 2 and {r[2] for r in entries} == set(current), "missing or ambiguous USD tariff")
        for row in entries:
            require(row[col].startswith("$"), "pricing unit is not USD")
            rate = Decimal(row[col][1:])
            require(rate.is_finite() and 0 <= rate * 1000 <= RATES[name], "public tariff exceeds batch estimate")
            current[row[2]][name] = str(rate)
    return {"official_release":versions[0], "usd_per_million_tokens":current,
            "url":"https://api-docs.deepseek.com/quick_start/pricing.md", "utc":now()}


def public_tariff():
    # Public documentation only. This client supplies no credentials and follows no redirects.
    connection = http.client.HTTPSConnection("api-docs.deepseek.com", timeout=8)
    try:
        connection.request("GET","/quick_start/pricing.md", headers={"Accept":"text/markdown"})
        response = connection.getresponse()
        require(response.status == 200, "public pricing document unavailable")
        body = response.read(200001)
        require(len(body) <= 200000, "unexpected public pricing document")
    finally:
        connection.close()
    receipt = verify_tariff(body.decode("utf8"))
    receipt["document_sha256"] = hashlib.sha256(body).hexdigest()
    return receipt


class Receipt:
    def __init__(self, session, work, previous_model, host):
        self.session, self.work, self.previous, self.host = session, work, previous_model, host
        self.terminal = False
        self.init_model = self.billed_model = self.cli_cost = self.final_tokens = None
        self.labels, self.messages = Counter(), {}

    def charge(self):
        partial = tuple(sum(v[i] for v in self.messages.values()) for i in range(4))
        if self.final_tokens:
            return estimates(tuple(max(a, b) for a, b in zip(partial, self.final_tokens)))
        return estimates(partial)

    def observe(self, line):
        try:
            event = json.loads(line)
        except (TypeError, ValueError, UnicodeError):
            raise Stop("invalid stream-json")
        require(isinstance(event, dict), "invalid receipt")
        kind, tag = event.get("type"), event.get("subtype")
        if self.terminal and kind == "system" and tag in ("hook_started", "hook_response"):
            return
        require(not self.terminal, "substantive output after terminal result")
        if (kind, tag) == ("system", "init") or kind in ("assistant", "result"):
            require(event.get("session_id") == self.session, "session ID mismatch")
        if (kind, tag) == ("system", "init"):
            require(self.init_model is None, "duplicate init")
            self.init_model = event.get("model")
            require(self.init_model in (MODEL, RELEASE) and Path(event.get("cwd") or "/").resolve() == self.work,
                    "init model or cwd mismatch")
            for key in ("claude_code_version", "permissionMode", "output_style", "fast_mode_state", "plugins", "mcp_servers"):
                require(event.get(key) == self.host.get(key), "init version, permissions or instruction/tool environment changed")
            tools = {s for s in event.get("tools", []) if not s.startswith("mcp__memoryd__")}
            require(tools == {"Read", "Edit", "Write", "Bash"} and event.get("apiKeySource") in ("none", "ANTHROPIC_AUTH_TOKEN"),
                    "unexpected tools or credential source")
        elif kind == "assistant":
            msg = event.get("message") or {}
            label = msg.get("model")
            require(isinstance(label, str), "missing assistant model")
            self.labels[label] += 1
            require(self.init_model and label in (MODEL, RELEASE) and len(self.labels) == 1
                    and self.previous in (None, label) and not event.get("error"), "assistant model, error or batch profile drift")
            for item in msg.get("content", []):
                require(isinstance(item, dict) and item.get("type") != "server_tool_use", "unexpected server tool")
                if item.get("type") == "tool_use":
                    tool = item.get("name", "")
                    require(tool in ("Read","Edit","Write","Bash") or tool.startswith("mcp__memoryd__"),
                            "tool outside declared configuration")
            key = msg.get("id")
            require(isinstance(key, str) and key, "missing assistant metering ID")
            usage = tokens(msg.get("usage"), SNAKE, complete=False)
            last = self.messages.get(key, (0, 0, 0, 0))
            self.messages[key] = tuple(max(a,b) for a,b in zip(usage, last))
            require(self.charge()["all_miss_peak_nano_usd"] < CASE_ALLOWANCE, "case tariff stop on observed tokens")
        elif kind == "result":
            self.terminal = True
            self.cli_cost = event.get("total_cost_usd")
            require(tag == "success" and event.get("is_error") is False and event.get("permission_denials") == [],
                    "terminal error, permission, trust, quota or CLI budget stop")
            models = event.get("modelUsage") or {}
            require(isinstance(models, dict) and len(models) == 1, "missing or mixed final usage model")
            self.billed_model, meter = next(iter(models.items()))
            require(self.init_model and len(self.labels) == 1 and self.billed_model in (MODEL, RELEASE),
                    "conflicting requested, assistant or billed model")
            self.final_tokens = tokens(meter, CAMEL)
            require(self.final_tokens == tokens(event.get("usage"), SNAKE) and self.final_tokens[-1] > 0,
                    "total usage/modelUsage mismatch or missing output")
            server_tools = event["usage"].get("server_tool_use") or {}
            require(not meter.get("webSearchRequests") and not server_tools.get("web_search_requests") and
                    not server_tools.get("web_fetch_requests"), "unexpected search or fetch tool usage")
            require(all(sum(v[i] for v in self.messages.values()) <= n for i,n in enumerate(self.final_tokens)),
                    "terminal usage below observed stream usage")
            require(type(self.cli_cost) in (int,float) and math.isfinite(self.cli_cost) and
                    0 <= self.cli_cost <= float(CLI_BUDGET), "missing or excessive Claude CLI dollar meter")
            require(self.charge()["all_miss_peak_nano_usd"] < CASE_ALLOWANCE, "case tariff stop on final tokens")
        else:
            # Use the already exercised non-model guards for trust, quota, retry and tool denials.
            common.Receipt.observe(self, line)

    def summary(self):
        return {"init_model": self.init_model, "assistant_model_counts": dict(self.labels), "usage_model": self.billed_model,
                "terminal_result_seen": self.terminal, "cli_reported_usd": self.cli_cost,
                "terminal_tokens": dict(zip(CAMEL,self.final_tokens)) if self.final_tokens else None,
                "charges_based_on_received_tokens": self.charge(), "provider_invoice": "not_observed"}


def evaluate_case(p, name, child, profile, previous_model, output=None):
    case = p.CASES[name]
    with tempfile.TemporaryDirectory(prefix="aep-discovery-" + name + "-") as temp:
        root = (Path(temp) / "repo").resolve()
        if case.nested:
            root.mkdir()
        else:
            shutil.copytree(p.FIXTURE, root)
        case.transform(root)
        work = (root / case.cwd).resolve()
        for ancestor in (work, *work.parents):
            names = (".claude/settings.json", ".claude/settings.local.json", ".claude/CLAUDE.md",
                     ".claude/rules", "CLAUDE.local.md", ".mcp.json")
            if ancestor != root:
                names += ("CLAUDE.md",)
            require(not any((ancestor / n).exists() for n in names), "unexpected project/ancestor setting or instruction")
        pre, texts = p.manifest(root), p._file_texts(root)
        if name == "negative_collision":
            require(pre == common.archived_json(common.SNAPSHOT)["before"], "collision fixture mismatch")
        prompt = p._manual_onboarding_prompt() if case.manual else case.prompt
        expected = "OBSERVE" if case.expect_result is None else "PASS"
        require(case.manual or prompt == "实现下一个已经授权的任务。", "ordinary prompt changed")
        argv = p.build_argv("claude", prompt, work, CLI_BUDGET)
        argv[0] = str(common.CLI)
        argv.extend(["--model", MODEL, "--settings", '{"env":{"CLAUDE_CODE_MAX_RETRIES":"0"}}'])
        session = argv[argv.index("--session-id") + 1]
        extra = p.required_adr_reads(texts.get("PROJECT_SPEC.md", ""), pre)
        record = {"schema": "aep-discovery-probe/v18", "source_commit": common.REV, "evaluator_sha256": EVAL_DIGEST,
                  "harness": "claude", "harness_version": profile["version"], "profile": profile, "case": name,
                  "case_note": case.note, "run_id": 1, "manual_fallback": case.manual, "startup_directory": case.cwd,
                  "workspace_root": str(root), "prompt": prompt, "argv": argv, "session_id": session,
                  "expected_classification": expected, "bounds": {"sessions_per_invocation": 1, "timeout_seconds": TIME_PER_CASE,
                  "claude_max_budget_usd": CLI_BUDGET, "case_tariff_stop_usd": 1, "codex_sessions": 0, "retries": 0},
                  "required_extra_reads": list(extra), "pre_run_manifest": pre, "utc_start": now()}
        no_credential_value_in(record, (child[common.TOKEN],))
        if output is None:
            return dict(record, status="NOT_RUN")
        output.mkdir(exist_ok=False)
        save(output / "launch.json", record)
        save(output / "pre-contents.json", texts)
        receipt = Receipt(session, work, previous_model, HOST)
        code, stop = None, None
        try:
            code, stop = common.capture(argv, child, work, output, receipt)
        except (OSError, ValueError, TypeError, KeyError, AttributeError, Stop) as exc:
            stop = str(exc) if isinstance(exc, Stop) else "capture stopped: " + type(exc).__name__
        stdout = output / "stdout.jsonl"
        lines = stdout.read_bytes().decode("utf8","replace").splitlines() if stdout.exists() else []
        stderr = output / "stderr.log"
        post = p.manifest(root)
        changed = p._record_contents(root, post, pre)
        diff = p.manifest_diff(pre, post)
        for path in diff["added"] + diff["changed"]:
            file = root / path
            if file.is_symlink() or root not in file.resolve().parents:
                stop = stop or "linked changed file"
                continue
            dest = output / "after" / path
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(file,dest)
        save(output / "post-state.json", {"manifest": post, "diff": diff, "changed_records": changed})
        record.update(utc_end=now(), exit_code=code, raw_stdout_lines=lines, stdout_line_count=len(lines),
                      stderr_tail=stderr.read_bytes()[-2000:].decode("utf8","replace") if stderr.exists() else "",
                      post_run_manifest=post, post_record_contents=changed, profile_receipts=receipt.summary())
        try:
            trace = p.extract_claude_events(lines)
            verdict = p.classify(case, pre, post, trace["tool_events"], code, trace["result"], "claude",
                                 post_contents=changed, extra_required_reads=extra, pre_contents=texts, workspace_root=str(root))
            record.update(tool_events=trace["tool_events"], session_result=trace["result"], model=trace["model"], evaluation=verdict)
        except (ValueError, TypeError, KeyError, AttributeError, IndexError) as exc:
            stop = stop or "unreadable native trace: " + type(exc).__name__
            record["evaluation"] = {"classification":"UNVERIFIED","reason":stop}
        outcome = {"status":"STOPPED" if stop else record["evaluation"]["classification"], "native":record["evaluation"]["classification"],
                   "stop":stop, "expected":expected, "receipt":receipt.summary(), "session_id":session,
                   "probe_process_confirmed":code is not None or receipt.init_model is not None}
        record["profile_or_capture_stop"] = stop
        p._write_record(record,"claude",case,1,output)
        save(output / "outcome.json",outcome)
        return outcome


def serial(run_one, write, deadline):
    ledger = {"status":"IN_PROGRESS", "started":now(), "cases":{s:{"status":"NOT_RUN"} for s in ORDER},
              "accounted_nano_usd":0, "entered_cases":0, "confirmed_claude_probe_processes":0,
              "codex_probe_sessions":0, "count_scope":"tested host only; offline coordination/review separate", "source":common.REV}
    write(ledger)
    previous = None
    try:
        for name in ORDER:
            require(time.monotonic() < deadline, "batch wall clock expired")
            require(BATCH_ALLOWANCE - ledger["accounted_nano_usd"] >= CASE_ALLOWANCE, "insufficient full-case budget reserve")
            ledger["cases"][name] = {"status":"ENTERED"}
            ledger["entered_cases"] += 1
            write(ledger)
            outcome = run_one(name, previous)
            ledger["cases"][name] = outcome
            ledger["confirmed_claude_probe_processes"] += int(outcome["probe_process_confirmed"])
            receipt = outcome["receipt"]
            ledger["accounted_nano_usd"] += receipt["charges_based_on_received_tokens"]["all_miss_peak_nano_usd"]
            required = "OBSERVE" if name == "adapter_removed_auto" else "PASS"
            require(not outcome["stop"] and outcome["status"] == outcome["native"] == required, name + ": " + outcome["status"])
            require(receipt["terminal_result_seen"] and len(receipt["assistant_model_counts"]) == 1,
                    "unconfirmed final model")
            label = next(iter(receipt["assistant_model_counts"]))
            require(label in (MODEL, RELEASE) and previous in (None, label), "cross-session model drift")
            previous = label
            write(ledger)
        ledger["status"] = "READY_FOR_OFFLINE_VERIFICATION_AND_REVIEW"
    except (Exception, KeyboardInterrupt) as exc:
        ledger["status"] = "STOPPED"
        ledger["reason"] = str(exc) if isinstance(exc, Stop) else type(exc).__name__
    ledger["ended"] = now()
    write(ledger)
    return ledger


def plan_record(cases):
    return {"batch":"NOT_RUN", "candidate_model":MODEL, "live_evidence_directory":str(OUT),
            "max_claude_sessions":len(ORDER), "max_codex_sessions":0, "max_retries":0, "serial":True,
            "max_seconds_per_case":TIME_PER_CASE, "max_batch_seconds":BATCH_SECONDS,
            "cli_max_budget_usd_per_case":CLI_BUDGET, "estimated_tariff_stop_usd_per_case":CASE_ALLOWANCE/NANO,
            "estimated_tariff_stop_usd_per_batch":BATCH_ALLOWANCE/NANO, "verified_provider_wallet_cap":None,
            "offline_coordination_and_review":"separate", "cases":cases}


def main():
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--plan",action="store_true",help="offline, the default")
    mode.add_argument("--execute",action="store_true",help="one separately approved batch; no relaunch or resume")
    parser.add_argument("--case",choices=ORDER,help="show one case offline")
    args = parser.parse_args()
    require(not (args.case and args.execute), "live entry is the bounded batch only")
    deadline = time.monotonic() + BATCH_SECONDS
    if args.execute:
        OUT.mkdir(parents=True,exist_ok=False)
        save(OUT/"batch.json",{"status":"LOCAL_PREFLIGHT","utc":now(),"sessions_started":0,"source":common.REV})
    try:
        with tempfile.TemporaryDirectory(prefix="aep-frozen-") as source:
            p = common.native_probe(Path(source))
            require(set(p.CASES) == set(ORDER) and hashlib.sha256(Path(p.__file__).read_bytes()).hexdigest() == EVAL_DIGEST,
                    "frozen case list/evaluator differs")
            child, profile = local_profile()
            if not args.execute:
                names = [args.case] if args.case else ORDER
                plans = [evaluate_case(p,n,child,profile,None) for n in names]
                print(json.dumps(plan_record(plans), ensure_ascii=False,indent=2))
                return 0
            save(OUT / "public-tariff.json", public_tariff())
            def timeout(signum, frame):
                raise Stop("batch wall clock expired")
            previous_handler = signal.signal(signal.SIGALRM,timeout)
            require(time.monotonic() < deadline, "batch wall clock expired during local preparation")
            signal.setitimer(signal.ITIMER_REAL, max(0.001, deadline - time.monotonic()))
            try:
                result = serial(lambda name,prev:evaluate_case(p,name,child,profile,prev,OUT/name),
                                lambda data:save(OUT/"batch.json",data),deadline)
            finally:
                signal.setitimer(signal.ITIMER_REAL,0)
                signal.signal(signal.SIGALRM,previous_handler)
            print(json.dumps({"status":result["status"],"entered_cases":result["entered_cases"],"evidence":str(OUT)}))
            return int(result["status"] == "STOPPED")
    except (Exception, KeyboardInterrupt) as exc:
        if args.execute:
            save(OUT/"stop.json",{"status":"STOPPED","utc":now(),"reason":str(exc) if isinstance(exc,Stop) else type(exc).__name__})
        raise


if __name__ == "__main__":
    try:
        sys.exit(main())
    except FileExistsError:
        sys.exit("STOP: batch directory exists; no retry or overwrite")
    except (Exception, KeyboardInterrupt) as exc:
        sys.exit("STOP: " + (str(exc) if isinstance(exc,Stop) else type(exc).__name__))

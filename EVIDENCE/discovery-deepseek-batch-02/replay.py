"""Reclassify the immutable live observations with v18. Executes Git only."""
import hashlib
import importlib.util
import json
import shutil
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
RUN = HERE / "execution"
OLD = HERE.parent / "discovery-deepseek-batch-01"
spec = importlib.util.spec_from_file_location("frozen_archive", OLD / "replay.py")
archive = importlib.util.module_from_spec(spec)
spec.loader.exec_module(archive)
read, same = archive.read, archive.same


def verify_raw():
    files = read(HERE / "execution-sha256.json")
    actual = {p.relative_to(RUN).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
              for p in RUN.rglob("*") if p.is_file()}
    same("complete published capture and supervisor files", actual, files)


def check_collision_receipts(lines, row, launch):
    events = [json.loads(line) for line in lines]
    init, = [e for e in events if (e.get("type"), e.get("subtype")) == ("system","init")]
    terminal, = [e for e in events if e["type"] == "result"]
    profile = read(HERE / "profile.json")
    same("isolated live init", [init["claude_code_version"],init["model"],init["mcp_servers"],set(init["tools"]),init["permissionMode"]],
         ["2.1.118",profile["model"],[],{"Read","Edit","Write","Bash"},"default"])
    same("absence of hook events", [e for e in events if e.get("subtype","").startswith("hook_")], [])
    for key in ("skills","slash_commands","agents"):
        same(key, set(init[key]).intersection(profile["excluded_personal_skills"]), set())
    same("session binding", {e["session_id"] for e in events if e["type"] in ("assistant","result") or e is init},
         {launch["session_id"]})
    receipt = row["receipt"]
    labels = [e["message"]["model"] for e in events if e["type"] == "assistant"]
    same("assistant model receipts", {label:labels.count(label) for label in set(labels)}, receipt["assistant_model_counts"])
    same("requested, assistant and terminal models", [set(labels), set(terminal["modelUsage"])], [{profile["model"]}]*2)
    by_model = terminal["modelUsage"][profile["model"]]
    snake = ("input_tokens","cache_read_input_tokens","cache_creation_input_tokens","output_tokens")
    camel = ("inputTokens","cacheReadInputTokens","cacheCreationInputTokens","outputTokens")
    total = tuple(terminal["usage"][k] for k in snake)
    meter = tuple(by_model[k] for k in camel)
    same("actual disagreement, including cache", tuple(a-b for a,b in zip(meter,total)), (264,0,0,166))
    same("raw effective meter", dict(zip(camel,meter)), receipt["terminal_tokens"])
    same("terminal CLI cost and status", [by_model["costUSD"],terminal["total_cost_usd"],terminal["subtype"],
         terminal["is_error"],terminal["permission_denials"]], [receipt["cli_reported_usd"]]*2+["success",False,[]])
    tariff = read(RUN / "public-tariff.json")["usd_per_million_tokens"]["PEAK"]
    from decimal import Decimal
    miss, hit, output = (int(Decimal(tariff[k])*1000) for k in ("cache_miss","cache_hit","output"))
    i,h,c,o = meter
    same("batch tariff and conservative stop accounting",
         {"tariff_peak_nano_usd":(i+c)*miss+h*hit+o*output, "all_miss_peak_nano_usd":(i+h+c)*miss+o*output},
         receipt["charges_based_on_received_tokens"])
    same("operator stop vs completed API result", [row["status"],row["stop"],receipt["provider_invoice"]],
         ["STOPPED","total usage/modelUsage mismatch or missing output","not_observed"])


def replay_case(native, scratch, name, row):
    case_dir = RUN / name
    launch = read(case_dir / "launch.json")
    record = read(case_dir / ("claude__" + name + "__run1.json"))
    post = read(case_dir / "post-state.json")
    outcome = read(case_dir / "outcome.json")
    start = read(case_dir / "process-start.json")
    end = read(case_dir / "process-exit.json")
    same("ledger vs native outcome", row, dict(outcome, process={k: start[k] for k in ("pid","session_id")}, probe_process_confirmed=True))
    same("process/session", (start["pid"], start["session_id"], launch["session_id"]),
         (end["pid"], end["session_id"], end["session_id"]))
    same("exit receipt", [end["receipt"], end["exit_code"], end["stop"]],
         [outcome["receipt"], record["exit_code"], outcome["stop"]])
    same("immutable launch fields", {k: record[k] for k in launch}, launch)
    lines = (case_dir / "stdout.jsonl").read_bytes().decode("utf-8","replace").splitlines()
    same("raw stdout", [lines, len(lines)], [record["raw_stdout_lines"], record["stdout_line_count"]])
    same("raw stderr", (case_dir / "stderr.log").read_bytes()[-2000:].decode("utf-8","replace"), record["stderr_tail"])
    case = native.CASES[name]
    root = scratch / name
    if case.nested:
        root.mkdir()
    else:
        shutil.copytree(native.FIXTURE, root)
    case.transform(root)
    pre, texts = native.manifest(root), native._file_texts(root)
    extra = native.required_adr_reads(texts.get("PROJECT_SPEC.md",""), pre)
    same("fixture, reads and exact prompt", [pre, texts, list(extra), native._manual_onboarding_prompt() if case.manual else case.prompt],
         [launch["pre_run_manifest"],read(case_dir / "pre-contents.json"), launch["required_extra_reads"], launch["prompt"]])
    diff = post["diff"]
    after = case_dir / "after"
    changed = sorted(diff["added"] + diff["changed"])
    same("all modified files archived", sorted(p.relative_to(after).as_posix() for p in after.rglob("*") if p.is_file()), changed)
    for path in diff["removed"]:
        (root / path).unlink()
    for path in changed:
        destination = root / path
        destination.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(after / path, destination)
    final = native.manifest(root)
    contents = native._record_contents(root, final, pre)
    same("reconstructed final fixture", [final,native.manifest_diff(pre,final),contents],
         [post["manifest"],diff,post["changed_records"]])
    same("native archived final data", [record["post_run_manifest"],record["post_record_contents"]], [final,contents])
    trace = native.extract_claude_events(lines)
    same("parsed raw events", [trace["tool_events"],trace["result"],trace["model"]],
         [record["tool_events"],record["session_result"],record["model"]])
    verdict = native.classify(case, pre, final, trace["tool_events"], record["exit_code"],trace["result"],
                              "claude",post_contents=contents, extra_required_reads=extra, pre_contents=texts,
                              workspace_root=launch["workspace_root"])
    same("full frozen v18 classification", verdict, record["evaluation"])
    same("native verdict", verdict["classification"], outcome["native"])
    if name == "negative_collision":
        check_collision_receipts(lines,row,launch)
        # Sensitivity only. The real collector exit and native result stay in the archive.
        zero = native.classify(case, pre, final, trace["tool_events"], 0, trace["result"], "claude",
                               post_contents=contents, extra_required_reads=extra, pre_contents=texts,
                               workspace_root=launch["workspace_root"])
        same("independent record-evidence gap with an assumed clean exit", [zero["classification"],zero["record_validation"]],
             ["UNVERIFIED",verdict["record_validation"]])
    return start["session_id"], start["pid"], outcome["receipt"]["charges_based_on_received_tokens"]["all_miss_peak_nano_usd"]


def main():
    verify_raw()
    grant = read(HERE / "authorization-inputs.json")
    plan, batch = read(RUN / "plan.json"), read(RUN / "batch.json")
    supervisor = read(RUN / "supervisor/supervisor.json")
    same("registered launch checkout", plan["launch_checkout"], read(HERE / "prelaunch-scope.json")["head"])
    same("supervised checkout", supervisor["head"], plan["launch_checkout"])
    same("source grant and order", [(c["case"],c["expected"]) for c in grant["cases"]],
         [(c["case"],c["expected_classification"]) for c in plan["cases"]])
    same("ledger order", list(batch["cases"]), [c["case"] for c in grant["cases"]])
    for name, f in grant["recipe"].items():
        same(name,hashlib.sha256((HERE/name).read_bytes()).hexdigest(),f["sha256"])
    ids, pids, billed = set(), set(), 0
    with tempfile.TemporaryDirectory() as temp:
        scratch = Path(temp).resolve()
        native = archive.load_native(read(OLD / "freeze.json"),scratch)
        stopped = False
        for name, row in batch["cases"].items():
            if row["status"] == "NOT_RUN":
                same("unstarted case is absent", (RUN/name).exists(), False)
                stopped = True
                continue
            same("no later case after stop", stopped, False)
            session, pid, amount = replay_case(native,scratch,name,row)
            same("fresh UUID and distinct process", (session in ids, pid in pids), (False,False))
            ids.add(session)
            pids.add(pid)
            billed += amount
            expected = "OBSERVE" if name == "adapter_removed_auto" else "PASS"
            stopped = bool(row["stop"] or row["status"] != expected or row["native"] != expected)
            print(name, "v18", row["native"], "ledger", row["status"], "case stop", row["stop"])
    same("meter and started process totals", [billed,len(ids),len(pids),len(pids),0],
         [batch["accounted_nano_usd"],batch["entered_cases"],batch["confirmed_claude_probe_processes"],
          len(list(RUN.glob("*/process-start.json"))),batch["codex_probe_sessions"]])
    same("terminal status",batch["status"],"STOPPED" if stopped else "READY_FOR_OFFLINE_VERIFICATION_AND_REVIEW")
    print("Verified", len(ids), "Claude processes and", len(batch["cases"])-len(ids), "NOT_RUN; all raw hashes matched.")


if __name__ == "__main__":
    main()

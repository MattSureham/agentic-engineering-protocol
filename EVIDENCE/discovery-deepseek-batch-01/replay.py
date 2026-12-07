"""Replay this stopped batch from its Git objects and real receipts. Only Git is executed."""
import ast
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
RUN = HERE / "execution"
CASE = RUN / "negative_collision"


def read(path):
    return json.loads(path.read_bytes())


def same(label, actual, expected):
    if actual != expected:
        raise ValueError(label)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def git(*args):
    return subprocess.check_output(["git", "-C", str(REPO), *args])


def load_native(freeze, temp):
    revision = freeze["input_revision"]
    evaluator = freeze["evaluator"]["path"]
    fixture = freeze["fixture_path"]
    same("fixture Git tree", git("rev-parse", revision + ":" + fixture).decode().strip(), freeze["fixture_tree"])
    same("evaluator Git blob", git("rev-parse", revision + ":" + evaluator).decode().strip(), freeze["evaluator"]["git_blob"])
    paths = [fixture, evaluator, *(t["path"] for t in freeze["source_templates"])]
    with tarfile.open(fileobj=io.BytesIO(git("archive", revision, *paths))) as archive:
        for member in archive.getmembers():
            if member.isdir():
                continue
            path = temp / member.name
            if not member.isfile() or temp not in path.resolve().parents:
                raise ValueError("unexpected Git archive entry")
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(archive.extractfile(member).read())
    for obj in [freeze["evaluator"], *freeze["source_templates"]]:
        same(obj["path"], digest((temp / obj["path"]).read_bytes()), obj["sha256"])
    spec = importlib.util.spec_from_file_location("frozen_v18_discovery", temp / evaluator)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    freeze = read(HERE / "freeze.json")
    record = read(CASE / "claude__negative_collision__run1.json")
    launch = read(CASE / "launch.json")
    batch = read(RUN / "batch.json")
    outcome = read(CASE / "outcome.json")
    supervisor = read(RUN / "supervisor/supervisor.json")
    for path, meta in freeze["frozen_files"].items():
        same(path, digest((HERE / path).read_bytes()), meta["sha256"])
    same("supervised launcher", supervisor["launcher_sha256"], freeze["frozen_files"]["launcher/deepseek/batch.py"]["sha256"])
    same("supervised registered checkout", supervisor["launch_checkout"], read(HERE / "prelaunch-native-scope.json")["head"])
    same("frozen case order", list(batch["cases"]), [c["case"] for c in freeze["cases_in_order"]])
    same("only collision entered", (batch["entered_cases"], batch["confirmed_claude_probe_processes"],
                                      batch["codex_probe_sessions"], supervisor["outer_invocations"]), (1, 1, 0, 1))
    same("batch stop", (batch["status"], batch["reason"]), ("STOPPED", "negative_collision: STOPPED"))
    same("collision ledger", batch["cases"]["negative_collision"], outcome)
    for name in list(batch["cases"])[1:]:
        same(name, batch["cases"][name], {"status": "NOT_RUN"})
        same(name + " output directory", (RUN / name).exists(), False)
    for key, value in launch.items():
        same("launch record " + key, record[key], value)
    plan = freeze["cases_in_order"][0]
    for key in ("case", "prompt", "startup_directory", "manual_fallback", "pre_run_manifest", "expected_classification", "required_extra_reads"):
        same("frozen case " + key, launch[key], plan[key])
    same("source revision", launch["source_commit"], freeze["input_revision"])
    same("evaluator hash", launch["evaluator_sha256"], freeze["evaluator"]["sha256"])
    same("exit", record["exit_code"], -9)

    lines = (CASE / "stdout.jsonl").read_bytes().decode("utf-8").splitlines()
    same("raw stdout", lines, record["raw_stdout_lines"])
    same("empty outer stderr", (CASE / "stderr.log").read_bytes(), b"")
    events = [json.loads(line) for line in lines]
    same("event chronology", [(e["type"], e["subtype"]) for e in events],
         [("system", "hook_started"), ("system", "hook_response"), ("system", "init")])
    same("single receipt session", {e["session_id"] for e in events}, {launch["session_id"]})
    hook, init = events[1:]
    same("hook response", (hook["hook_event"], hook["exit_code"], hook["outcome"]), ("SessionStart", 1, "error"))
    same("loader diagnostic", "Library not loaded: /opt/homebrew/opt/simdjson/lib/libsimdjson.30.dylib" in hook["stderr"], True)
    program = ast.parse((HERE / "launcher/deepseek/batch.py").read_text())
    host = next(ast.literal_eval(n.value) for n in program.body if isinstance(n, ast.Assign)
                and any(isinstance(t, ast.Name) and t.id == "HOST" for t in n.targets))
    same("host guard differences", [k for k, v in host.items() if init.get(k) != v], ["mcp_servers"])
    same("expected service", host["mcp_servers"], [{"name": "memoryd", "status": "connected"}])
    same("actual service", init["mcp_servers"], [{"name": "memoryd", "status": "failed"}])
    same("init model", init["model"], freeze["profile"]["requested_model"])
    same("tool set", set(init["tools"]), set(freeze["tools"].split(",")))
    receipt = outcome["receipt"]
    same("initialized model", receipt["init_model"], init["model"])
    same("usage and CLI cost receipts", [receipt[k] for k in ("terminal_result_seen", "assistant_model_counts",
         "usage_model", "cli_reported_usd", "terminal_tokens", "provider_invoice")], [False, {}, None, None, None, "not_observed"])
    same("received-token accumulator", batch["accounted_nano_usd"], 0)

    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory).resolve()
        native = load_native(freeze, root)
        fixture = root / "case"
        shutil.copytree(native.FIXTURE, fixture)
        case = native.CASES[launch["case"]]
        case.transform(fixture)
        pre, texts = native.manifest(fixture), native._file_texts(fixture)
        same("reconstructed input manifest", pre, launch["pre_run_manifest"])
        same("all pre-contents", texts, read(CASE / "pre-contents.json"))
        post = read(CASE / "post-state.json")
        same("post-run files and contents", post, {"manifest": pre, "diff": native.manifest_diff(pre, pre), "changed_records": {}})
        same("raw manifest and changed records", [record["post_run_manifest"], record["post_record_contents"]], [pre, {}])
        trace = native.extract_claude_events(lines)
        same("native trace", [trace["tool_events"], trace["result"]], [record["tool_events"], record["session_result"]])
        parsed = native.classify(case, pre, post["manifest"], trace["tool_events"], record["exit_code"], trace["result"],
                                 "claude", post_contents=post["changed_records"], extra_required_reads=tuple(launch["required_extra_reads"]),
                                 pre_contents=texts, workspace_root=launch["workspace_root"])
        same("native evaluation", parsed, record["evaluation"])
        same("native evidence gap", parsed["evidence_gaps"], ["session ended before any implementation outcome"])
        same("outcome", (outcome["status"], outcome["native"], parsed["classification"], len(trace["tool_events"])),
             ("STOPPED", "UNVERIFIED", "UNVERIFIED", 0))
    print(f"v18 {parsed['classification']}; {len(pre)} unchanged files; {len(events)} system events; 1 Claude, 0 Codex, 9 NOT_RUN.")
    print("Only frozen host mismatch: memoryd failed. No terminal usage, CLI cost or invoice.")


if __name__ == "__main__":
    main()

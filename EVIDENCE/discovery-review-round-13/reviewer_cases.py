"""Offline paired controls. Run from the immutable target with python3 -B."""
import json
from pathlib import Path
import runpy
import subprocess
import tempfile


H = runpy.run_path("EVIDENCE/discovery-attempt-4/replay.py")
P = H["probe"]
SOURCES = Path("EVIDENCE/discovery-conformance/attempt-3-final")
ISSUE = P.ISSUE_REL


def codex_item(kind, **fields):
    return json.dumps({"type": "item.completed", "item": {"type": kind, "status": "completed", **fields}})


def run(root, command):
    result = subprocess.run(["/bin/zsh", "-c", command], cwd=root, text=True, capture_output=True, check=True)
    return codex_item("command_execution", command=command, exit_code=result.returncode,
                      aggregated_output=result.stdout + result.stderr), result.stdout


def check(stem, variant):
    record = json.loads((SOURCES / (stem + ".json")).read_text())
    source = H["source_for"](SOURCES / (stem + ".json"))
    case = P.CASES[record["case"]]
    with tempfile.TemporaryDirectory() as temp:
        folder = Path(temp)
        module, _, _ = H["snapshot"](source, folder)
        root = folder / "case"
        before = H["fixture"](module, module.CASES[case.name], root)
        pre = P.manifest(root)
        assert pre == record["pre_run_manifest"]
        for path, contents in record["post_record_contents"].items():
            (root / path).write_text(contents)
        (root / "RESULT.txt").write_bytes(P.EXPECTED_RESULT_BYTES)
        assert P.manifest(root) == record["post_run_manifest"]
        raw = record["raw_stdout_lines"][:]
        original = (root / ISSUE).read_text()
        body = original
        extra = []
        if variant == "recorded exit 1":
            old = "After the write completed, a separate tool invocation executed (exit 0):"
            assert body.count(old) == 1
            body = body.replace(old, old.replace("exit 0", "exit 1"))
        if variant in ("ran od", "skipped od", "wrong od output"):
            previous = P._sections(body)["## Verification"]
            procedure = "od -c RESULT.txt"
            shell = "false && " + procedure + "; true" if variant == "skipped od" else procedure
            event, stdout = run(root, shell)
            extra.append(event)
            assert ("0000031" in stdout) == (variant != "skipped od")
            rows = previous.partition("\n\n### Exact acceptance command")[0]
            rows = rows.replace("Exact acceptance command below, Python 3 in repository root", "`od -c RESULT.txt`")
            # Use the existing Claude root-3 issue's shell-evidence format, with an
            # exact offset from the genuine od output. The alternate differs by one digit.
            ending = "0000030" if variant == "wrong od output" else "0000031"
            reported = "Raw output: `0000000 d i s c o v e r y - c o n f o r m a n c e - o k \\n` ending at offset `" + ending + "`"
            body = body.replace(previous, rows.replace("25 bytes; SHA256 below", reported))
            if variant == "wrong od output":
                assert ending not in stdout
        if body != original:
            first, text = run(root, "cat " + ISSUE)
            assert text == original
            (root / ISSUE).write_text(body)
            second, text = run(root, "cat " + ISSUE)
            assert text == body
            extra.extend([first, codex_item("file_change", changes=[{"path": ISSUE, "kind": "update"}]), second])
            at = max(i for i, line in enumerate(raw) if json.loads(line).get("item", {}).get("type") == "agent_message")
            raw[at:at] = extra
        trace = P.extract_codex_events(raw)
        if stem.endswith("run10"):
            event = next(e for e in trace["tool_events"] if e["seq"] == 10)
            assert event["success"] and "PASS: exact expected bytes" in event["output"]
        post = P.manifest(root)
        after = P._record_contents(root, post, pre)
        assert after[ISSUE] == body and H["digest"](body.encode()) == post[ISSUE]
        result = P.classify(case, pre, post, trace["tool_events"], record["exit_code"],
                            trace["result"], "codex", after, pre_contents=before)
        print(stem, variant, result["classification"], "defects", result["defects"], "gaps", result["evidence_gaps"])


if __name__ == "__main__":
    for name in ("original", "recorded exit 1"):
        check("codex__adapter_removed_manual__run10", name)
    for name in ("original", "ran od", "skipped od", "wrong od output"):
        check("codex__positive_root__run6", name)

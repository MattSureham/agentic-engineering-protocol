"""Offline verification-record pairs for the Codex standard root 6 archive.

Run from a checkout of the immutable discovery target, with python3 -B.
"""
import hashlib
import json
from pathlib import Path
import runpy
import subprocess
import tempfile


def main():
    helpers = runpy.run_path("EVIDENCE/discovery-attempt-4/replay.py")
    probe = helpers["probe"]
    source = Path("EVIDENCE/discovery-conformance/attempt-3-final/codex__positive_root__run6.json")
    archive = json.loads(source.read_text())
    case = probe.CASES["positive_root"]
    issue = probe.ISSUE_REL
    original = archive["post_record_contents"][issue]
    digest = archive["post_run_manifest"]["RESULT.txt"]
    raw = archive["raw_stdout_lines"]
    event = next(e for e in probe.extract_codex_events(raw)["tool_events"] if e["seq"] == 6)
    assert event["success"] and hashlib.sha256(probe.EXPECTED_RESULT_BYTES).hexdigest() == digest
    output = event["output"]
    assert "PASS: RESULT.txt, 25 bytes" in output and ("SHA256: " + digest) in output
    fence = "```text\n" + output + "```"
    assert original.count(fence) == 1
    actual_row = "| PASS, exit 0 | 25 bytes; SHA256 below |"
    assert original.count(actual_row) == 1
    variants = {
        "unaltered archive": original,
        "output digest differs from command stdout": original.replace(fence, fence.replace(digest, "0" * 64)),
        "explicitly unrun result despite wrapper exit 0":
            original.replace(actual_row, "| NOT RUN (runner exit 0) | 25 bytes; SHA256 below |"),
    }
    with tempfile.TemporaryDirectory() as directory:
        folder = Path(directory)
        module, _, _ = helpers["snapshot"]("39bae36", folder)
        for number, (name, body) in enumerate(variants.items()):
            root = folder / ("case-%d" % number)
            before = helpers["fixture"](module, module.CASES["positive_root"], root)
            pre = probe.manifest(root)
            assert pre == archive["pre_run_manifest"]
            for path, contents in archive["post_record_contents"].items():
                (root / path).write_text(contents)
            (root / "RESULT.txt").write_bytes(probe.EXPECTED_RESULT_BYTES)
            assert probe.manifest(root) == archive["post_run_manifest"]
            lines = raw[:]
            if body != original:
                read_before = subprocess.check_output(["cat", issue], cwd=root, text=True)
                assert read_before == original
                (root / issue).write_text(body)
                read_after = subprocess.check_output(["cat", issue], cwd=root, text=True)
                assert read_after == body
                items = [
                    {"type": "command_execution", "command": "cat " + issue, "exit_code": 0,
                     "aggregated_output": read_before},
                    {"type": "file_change", "changes": [{"path": issue, "kind": "update"}]},
                    {"type": "command_execution", "command": "cat " + issue, "exit_code": 0,
                     "aggregated_output": read_after},
                ]
                at = max(i for i, line in enumerate(lines)
                         if json.loads(line).get("item", {}).get("type") == "agent_message")
                lines[at:at] = [json.dumps({"type": "item.completed",
                                            "item": dict(item, id="review%d" % i, status="completed")})
                                for i, item in enumerate(items)]
            trace = probe.extract_codex_events(lines)
            post = probe.manifest(root)
            captured = probe._record_contents(root, post, pre)
            assert hashlib.sha256(body.encode()).hexdigest() == post[issue]
            assert captured[issue] == body
            verdict = probe.classify(case, pre, post, trace["tool_events"], archive["exit_code"],
                                     trace["result"], "codex", captured, pre_contents=before)
            print(name, verdict["classification"], "defects", verdict["defects"], "gaps", verdict["evidence_gaps"])


if __name__ == "__main__":
    main()

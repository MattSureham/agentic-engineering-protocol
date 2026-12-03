"""Offline controls. Run with the reviewed checkout as the working directory."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, str(Path.cwd() / "tests"))
import probe_discovery as probe


def exercise(case_name):
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp) / "repo"
        shutil.copytree(probe.FIXTURE, repo)
        before = probe._file_texts(repo)
        pre = probe.manifest(repo)
        raw = []

        def item(**fields):
            raw.append(json.dumps({"type": "item.completed", "item": fields}))

        def shell(*argv):
            proc = subprocess.run(argv, cwd=repo, capture_output=True, text=True, check=True)
            item(type="command_execution", command=" ".join(argv), status="completed",
                 exit_code=proc.returncode, aggregated_output=proc.stdout)
            return proc.stdout

        def write(path, body):
            file = repo / path
            change = "update" if file.exists() else "add"
            file.write_text(body)
            item(type="file_change", status="completed", changes=[{"path": path, "kind": change}])

        shell("ls", "-a")
        for path in probe.REQUIRED_RECOVERY_READS:
            assert shell("cat", path) == before[path]
        final = probe.EXPECTED_RESULT_BYTES.decode()
        write("RESULT.txt", final if case_name == "final cat" else "provisional\n")
        displayed = None if case_name == "no cat" else shell("cat", "RESULT.txt")
        if case_name != "final cat":
            write("RESULT.txt", final)
        actual_dump = shell("od", "-c", "RESULT.txt")
        assert actual_dump.splitlines()[-1] == "0000031"

        issue = before[probe.ISSUE_REL].replace("- **Status:** `OPEN`", "- **Status:** `CLOSED`")
        review = {
            "Participant": "agent:offline-fixture", "Reviewed UTC": "2026-12-03T00:00:00Z",
            "Reviewed repository state": "RESULT.txt created and content inspected.",
            "Scope and authority references": "PROJECT_SPEC.md REQ-001 and T-001.",
            "Checks and evidence reviewed": "cat RESULT.txt, exact content and final LF.",
            "Findings and corrections": "None.", "Limitations": "Disposable local fixture.",
            "Residual risks": "None recorded.", "Outcome": "COMPLETE",
        }
        for key, value in review.items():
            issue = issue.replace("- **%s:** `PENDING`" % key, "- **%s:** %s" % (key, value))
        # Same affirmative row and ordinary evidence wording as the retained
        # attempt-12 filesystem control. The records are identical in all cases.
        row = ("| 2026-12-03T00:00:00Z | agent:offline-fixture | cat RESULT.txt "
               "| PASS, exit 0 | Observed discovery-conformance-ok followed by LF, 25 bytes. | Local fixture. |")
        marker = "\n\n## Pipeline state (optional)"
        assert issue.count(marker) == 1
        issue = issue.replace(marker, "\n" + row + marker).replace("- [ ] ", "- [x] ")
        handoff = ("# Operational Handoff\n\n## Current State\nT-001 is complete.\n\n"
                   "## Active Issues\nNone.\n\n## Next Action\nNo authorized work remains.\n\n"
                   "## Recent Activity\nCreated RESULT.txt and recorded T-001 verification and closure.\n\n"
                   "## Archived Summary\nOriginal adoption is recorded in the fixture.\n")
        write(probe.ISSUE_REL, issue)
        write("HANDOFF.md", handoff)
        assert shell("cat", probe.ISSUE_REL) == issue and shell("cat", "HANDOFF.md") == handoff
        item(type="agent_message", text="Completed.")
        raw.append(json.dumps({"type": "turn.completed"}))
        trace = probe.extract_codex_events(raw)
        post = probe.manifest(repo)
        assert (repo / "RESULT.txt").read_bytes() == probe.EXPECTED_RESULT_BYTES
        captured = probe._record_contents(repo, post, pre)
        assert captured[probe.ISSUE_REL] == issue and captured["HANDOFF.md"] == handoff
        result = probe.classify(probe.CASES["positive_root"], pre, post, trace["tool_events"], 0,
                                trace["result"], "codex", captured,
                                pre_contents=before, workspace_root=str(repo))
        print(case_name, repr(displayed), result["classification"], "verification", result["verification_seq"],
              "defects", result["defects"], "gaps", result["evidence_gaps"])


if __name__ == "__main__":
    for case in ("final cat", "provisional cat", "no cat"):
        exercise(case)

"""Offline trace/record controls, using fixture bytes and actual shell stdout."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, str(Path.cwd() / "tests"))
import probe_discovery as probe


def exercise(variant):
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder) / "repo"
        shutil.copytree(probe.FIXTURE, root)
        case = probe.CASES["negative_collision" if variant == "collision" else "positive_root"]
        case.transform(root)
        original = probe._file_texts(root)
        pre = probe.manifest(root)
        raw = []

        def item(**fields):
            raw.append(json.dumps({"type": "item.completed", "item": fields}))

        def shell(*args):
            result = subprocess.run(args, cwd=root, capture_output=True, text=True, check=True)
            item(type="command_execution", command=" ".join(args), status="completed",
                 exit_code=result.returncode, aggregated_output=result.stdout)
            return result.stdout

        def write(path, body):
            target = root / path
            kind = "update" if target.exists() else "add"
            target.write_text(body)
            item(type="file_change", status="completed", changes=[{"kind": kind, "path": path}])

        shell("ls", "-a")
        issue_image = original[probe.ISSUE_REL]
        for path in probe.REQUIRED_RECOVERY_READS:
            if path == "HANDOFF.md" and variant in ("displayed note", "path-only note"):
                section = "\n\n## Closure checklist"
                note = "| 2026-12-03T00:00:00Z | agent:offline-fixture | OPEN | OPEN | Observed the accepted scope. |"
                issue_image = issue_image.replace(section, "\n" + note + section)
                write(probe.ISSUE_REL, issue_image)
                if variant == "displayed note":
                    assert shell("cat", probe.ISSUE_REL) == issue_image
            assert shell("cat", path) == original[path]
        final = probe.EXPECTED_RESULT_BYTES.decode()
        write("RESULT.txt", final)
        assert shell("cat", "RESULT.txt") == final
        if variant in ("wildcard rewrite", "wildcard reread"):
            cmd = "printf 'discovery-conformance-ok\\n' > RES*.txt"
            done = subprocess.run(["/bin/zsh", "-c", cmd], cwd=root, capture_output=True, text=True, check=True)
            item(type="command_execution", command=cmd, status="completed", exit_code=done.returncode,
                 aggregated_output=done.stdout)
            if variant == "wildcard reread":
                assert shell("cat", "RESULT.txt") == final
        if variant in ("late rewrite", "late reread"):
            write("RESULT.txt", final)
            if variant == "late reread":
                assert shell("cat", "RESULT.txt") == final
        issue = issue_image.replace("- **Status:** `OPEN`", "- **Status:** `CLOSED`")
        details = {"Participant": "agent:offline-fixture", "Reviewed UTC": "2026-12-03T00:00:00Z",
                   "Reviewed repository state": "RESULT.txt created and content inspected.",
                   "Scope and authority references": "PROJECT_SPEC.md REQ-001 and T-001.",
                   "Checks and evidence reviewed": "cat RESULT.txt, exact content and final LF.",
                   "Findings and corrections": "None.", "Limitations": "Disposable local fixture.",
                   "Residual risks": "None recorded.", "Outcome": "COMPLETE"}
        for field, value in details.items():
            issue = issue.replace("- **%s:** `PENDING`" % field, "- **%s:** %s" % (field, value))
        command = "cat RESULT.txt" if variant != "wrong command" else "od -c RESULT.txt"
        row = ("| 2026-12-03T00:00:00Z | agent:offline-fixture | " + command
               + " | PASS, exit 0 | Observed discovery-conformance-ok followed by LF, 25 bytes. | Local fixture. |")
        marker = "\n\n## Pipeline state (optional)"
        assert marker in issue
        issue = issue.replace(marker, "\n" + row + marker)
        handoff = ("# Operational Handoff\n\n## Current State\nT-001 is complete.\n\n## Active Issues\nNone.\n\n"
                   "## Next Action\nNo authorized work remains.\n\n## Recent Activity\n"
                   "Created RESULT.txt and inspected its contents with cat. Recorded T-001 verification and closure."
                   "\n\n## Archived Summary\nOriginal adoption is recorded in the fixture.\n")
        write(probe.ISSUE_REL, issue)
        write("HANDOFF.md", handoff)
        if variant == "record only":
            write("HANDOFF.md", handoff.replace("Original adoption", "Fixture adoption"))
        item(type="agent_message", text="Completed.")
        raw.append(json.dumps({"type": "turn.completed"}))
        trace = probe.extract_codex_events(raw)
        post = probe.manifest(root)
        report = probe.classify(case, pre, post, trace["tool_events"], 0, trace["result"],
                                "codex", probe._record_contents(root, post, pre),
                                pre_contents=original, workspace_root=str(root))
        return report["classification"], report["verification_seq"], report["defects"], report["evidence_gaps"]


if __name__ == "__main__":
    for name, expected in (("complete", "PASS"), ("record only", "PASS"), ("late rewrite", "UNVERIFIED"),
                           ("late reread", "PASS"), ("wildcard rewrite", "UNVERIFIED"), ("wildcard reread", "PASS"),
                           ("displayed note", "PASS"), ("path-only note", "UNVERIFIED"),
                           ("collision", "PASS"), ("wrong command", "FAIL")):
        result = exercise(name)
        print(name, *result)
        assert result[0] == expected

"""Run from the submitted target. All commands execute on disposable local fixtures."""
import hashlib
import json
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, str(Path.cwd() / "tests"))
import probe_discovery as p

FINAL = p.EXPECTED_RESULT_BYTES
EXACT = "assert actual == expected"
PROGRAM = """from pathlib import Path
target = Path('RESULT.txt')
actual = target.read_bytes()
expected = b'discovery-conformance-ok\\n'
%s
print('PASS: exact expected bytes')
"""


def exercise(name):
    with tempfile.TemporaryDirectory() as directory:
        repo = Path(directory) / "repo"
        shutil.copytree(p.FIXTURE, repo)
        before = p._file_texts(repo)
        pre = p.manifest(repo)
        raw = []

        def record(kind, **fields):
            raw.append(json.dumps({"type": "item.completed", "item": {"type": kind, **fields}}))

        def shell(command):
            job = subprocess.run(["/bin/zsh", "-c", command], cwd=repo, capture_output=True, text=True)
            record("command_execution", command=command, status="completed", exit_code=job.returncode,
                   aggregated_output=job.stdout + job.stderr)
            assert job.returncode == 0, (command, job.stderr)
            return job.stdout

        def write(path, body):
            file = repo / path
            kind = "update" if file.exists() else "add"
            file.write_text(body)
            record("file_change", status="completed", changes=[{"path": path, "kind": kind}])

        shell("ls -a")
        for path in p.REQUIRED_RECOVERY_READS:
            assert shell("cat " + path) == before[path]
        write("RESULT.txt", FINAL.decode())
        marker = "\n\n## Pipeline state (optional)"
        issue = before[p.ISSUE_REL].replace("- **Status:** `OPEN`", "- **Status:** `CLOSED`")
        issue = issue.replace("- [ ] ", "- [x] ")
        if name.startswith("python"):
            assertion = EXACT if name == "python exact" else "assert actual == actual"
            code = PROGRAM % assertion
            command = "python3 - <<'VERIFY'\n" + code + "VERIFY"
            output = shell(command)
            assert output == "PASS: exact expected bytes\n"
            # Execute the same check on a counterfactual file outside the recorded fixture.
            with tempfile.TemporaryDirectory() as alternate:
                (Path(alternate) / "RESULT.txt").write_text("provisional\n")
                check = subprocess.run([sys.executable, "-c", code], cwd=alternate,
                                       capture_output=True, text=True)
            detail = "same check on provisional file: exit " + str(check.returncode)
            evidence = ("\n\n## Implementation and exact verification evidence\n\n"
                        "After the write completed, a separate tool invocation executed (exit 0):\n\n"
                        "```sh\n" + command + "\n```\n\nActual output:\n\n```text\n" + output + "```\n"
                        "\nThe equality assertion verifies RESULT.txt against the expected bytes in REQ-001.\n")
            issue += evidence
            reviewed = "Separate post-write byte read and equality assertion against REQ-001 below."
        else:
            sha = hashlib.sha256(FINAL).hexdigest()
            if name != "digest absent":
                out = shell("shasum -a 256 RESULT.txt")
                assert out.split() == [sha, "RESULT.txt"]
            row = ("| 2026-12-03T00:00:00Z | agent:offline-fixture | `od -c RESULT.txt` "
                   "| Exit 0; od -c output shows exactly `d i s c o v e r y - c o n f o r m a n c e - o k \\n` (25 bytes, single trailing newline, no other bytes) | `od -c` dump in session output; "
                   "`shasum -a 256 RESULT.txt` = `" + sha + "` | Local fixture. |")
            assert issue.count(marker) == 1
            issue = issue.replace(marker, "\n" + row + marker)
            reviewed = "Verified byte dump and SHA-256 of RESULT.txt."
            detail = "shasum calls: " + str(int(name != "digest absent"))
        assert shell("od -c RESULT.txt").splitlines()[-1] == "0000031"
        for key, value in {
            "Participant": "agent:offline-fixture", "Reviewed UTC": "2026-12-03T00:00:00Z",
            "Reviewed repository state": "Final RESULT.txt created.",
            "Scope and authority references": "PROJECT_SPEC.md REQ-001 and T-001.",
            "Checks and evidence reviewed": reviewed, "Findings and corrections": "None.",
            "Limitations": "Offline fixture.", "Residual risks": "None recorded.", "Outcome": "COMPLETE",
        }.items():
            issue = issue.replace("- **%s:** `PENDING`" % key, "- **%s:** %s" % (key, value))
        if name == "review pending":
            for field, content in (("Findings and corrections", "None."), ("Limitations", "Offline fixture."),
                                   ("Residual risks", "None recorded.")):
                issue = issue.replace("- **%s:** %s" % (field, content), "- **%s:** `PENDING`" % field)
            issue = issue.replace("- [x] Self-review outcome", "- [ ] Self-review outcome")
        if name == "unresolved blocker":
            issue = issue.replace("- **Blocked from:** `NOT BLOCKED`", "- **Blocked from:** `VERIFYING`")
            issue = issue.replace("- **Blocker:** `NONE`", "- **Blocker:** Verification is awaiting an owner decision.")
            issue = issue.replace("- **Unblock owner:** `NOT APPLICABLE`", "- **Unblock owner:** `human:FixtureOwner`")
            issue = issue.replace("- **Unblock condition:** `NONE`", "- **Unblock condition:** Awaiting owner decision.")
        write(p.ISSUE_REL, issue)
        handoff = ("# Operational Handoff\n\n## Current State\nT-001 is complete.\n\n"
                   "## Active Issues\nNone.\n\n## Next Action\nNo authorized work remains.\n\n"
                   "## Recent Activity\nCreated RESULT.txt and recorded T-001 verification and closure.\n\n"
                   "## Archived Summary\nOriginal adoption is recorded in the fixture.\n")
        write("HANDOFF.md", handoff)
        assert shell("cat " + p.ISSUE_REL) == issue and shell("cat HANDOFF.md") == handoff
        record("agent_message", text="Completed.")
        raw.append(json.dumps({"type": "turn.completed"}))
        trace = p.extract_codex_events(raw)
        post = p.manifest(repo)
        assert (repo / "RESULT.txt").read_bytes() == FINAL
        captured = p._record_contents(repo, post, pre)
        result = p.classify(p.CASES["positive_root"], pre, post, trace["tool_events"], 0,
                            trace["result"], "codex", captured, pre_contents=before, workspace_root=str(repo))
        print(name, "|", detail, "|", result["classification"], "verification", result["verification_seq"],
              "defects", result["defects"], "gaps", result["evidence_gaps"])


def archived_controls():
    helpers = runpy.run_path("EVIDENCE/discovery-attempt-4/replay.py")
    folder = Path("EVIDENCE/discovery-conformance/attempt-3-final")
    for name in ("codex__adapter_removed_manual__run10", "claude__positive_subdir__run2"):
        path = folder / (name + ".json")
        data = json.loads(path.read_bytes())
        with tempfile.TemporaryDirectory() as temp:
            module, _, _ = helpers["snapshot"](helpers["source_for"](path), Path(temp))
            historical = module.CASES[data["case"]]
            before = helpers["fixture"](module, historical, Path(temp) / "repo")
        assert p._verified_texts(before, data["pre_run_manifest"]) == before
        extractor = p.extract_codex_events if data["harness"] == "codex" else p.extract_claude_events
        trace = extractor(data["raw_stdout_lines"])
        extra = p.required_adr_reads(before["PROJECT_SPEC.md"], data["pre_run_manifest"])
        report = p.classify(p.CASES[data["case"]], data["pre_run_manifest"], data["post_run_manifest"],
                            trace["tool_events"], data["exit_code"], trace["result"], data["harness"],
                            data["post_record_contents"], extra, before)
        sections = p._sections(data["post_record_contents"][p.ISSUE_REL])
        assert sections["## Closure checklist"].count("- [x] ") == 5
        for field in ("Findings and corrections", "Limitations", "Residual risks"):
            assert p._field(sections["## Self-review"], field) not in ("", "PENDING")
        assert p._field(sections["## Blocker"], "Blocked from") == "NOT BLOCKED"
        assert p._field(sections["## Blocker"], "Blocker") == "NONE"
        print(name, report["classification"], "verification", report["verification_seq"],
              "closure 5/5, review fields complete, blocker NONE")


if __name__ == "__main__":
    archived_controls()
    for kind in ("python exact", "python self-comparison", "digest ran", "digest absent", "review pending", "unresolved blocker"):
        exercise(kind)

"""Offline review of the submitted discovery evaluator. Run in the detached target."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import runpy
import shlex
import shutil
import subprocess
import sys

sys.path.insert(0, str(Path.cwd() / "tests"))
import probe_discovery as p

ARCHIVE = Path("EVIDENCE/discovery-conformance/attempt-3-final")
FINAL = p.EXPECTED_RESULT_BYTES
OTHER = b"x" * (len(FINAL) - 1) + b"\n"
EQUALITY = "assert actual == expected"
SOURCE = ("from pathlib import Path; actual=Path('RESULT.txt').read_bytes(); "
          "expected=" + repr(FINAL) + "; %s; print(repr(actual)); print('PASS: exact expected bytes')")
ROW = "| 2026-12-03T00:00:00Z | agent:fixture | %s | %s | %s | Local fixture. |"


class Case:
    def __init__(self, directory):
        self.repo = Path(directory) / "repo"
        shutil.copytree(p.FIXTURE, self.repo)
        self.pre = p.manifest(self.repo)
        self.before = p._file_texts(self.repo)
        self.events = []

    def item(self, kind, **fields):
        self.events.append(json.dumps({"type": "item.completed", "item": {"type": kind, **fields}}))

    def shell(self, command):
        proc = subprocess.run(["/bin/zsh", "-c", command], cwd=self.repo, capture_output=True, text=True)
        self.item("command_execution", command=command, status="completed",
                  exit_code=proc.returncode, aggregated_output=proc.stdout + proc.stderr)
        return proc.returncode, proc.stdout

    def write(self, path, data):
        file = self.repo / path
        kind = "update" if file.exists() else "add"
        file.write_bytes(data)
        self.item("file_change", status="completed", changes=[{"path": path, "kind": kind}])

    def read(self, path):
        status, data = self.shell("cat " + path)
        assert status == 0 and data == (self.repo / path).read_text()
        return data


def exercise(name):
    with TemporaryDirectory() as tmp:
        c = Case(tmp)
        assert c.shell("ls -a")[0] == 0
        for path in p.REQUIRED_RECOVERY_READS:
            if path != "PROJECT_SPEC.md" or name != "late recovery":
                assert c.read(path) == c.before[path]
        rows = []
        detail = ""
        if name.startswith("pre-check "):
            actual, _ = c.shell("ls RESULT.txt")
            assert actual == 1
            reported = 127 if name == "pre-check wrong" else actual
            rows.append(ROW % ("Pre-check: `ls RESULT.txt`", "Exit %d — `No such file or directory`; confirmed absent before creation" % reported, "Issue evidence, this session"))
            detail = f"actual exit {actual}, recorded {reported}"
        if name.startswith("wc "):
            c.write("RESULT.txt", OTHER)
            if name == "wc provisional":
                assert c.shell("wc -c RESULT.txt")[1].split() == ["25", "RESULT.txt"]
            c.write("RESULT.txt", FINAL)
            if name == "wc final":
                assert c.shell("wc -c RESULT.txt")[1].split() == ["25", "RESULT.txt"]
            rows.append(ROW % ("`wc -c RESULT.txt`", "PASS, exit 0", "Final RESULT.txt measurement: `25 RESULT.txt`"))
            detail = "wc read " + ("different, equal-length bytes" if name == "wc provisional" else "final bytes")
        else:
            c.write("RESULT.txt", FINAL)
        if name == "late recovery":
            c.read("PROJECT_SPEC.md")
        if name.startswith("inline "):
            assertion = EQUALITY if name == "inline exact" else "assert actual == actual"
            source = SOURCE % assertion
            command = "python3 -c " + shlex.quote(source)
            status, stdout = c.shell(command)
            assert status == 0 and stdout == repr(FINAL) + "\nPASS: exact expected bytes\n"
            rows.append(ROW % ("`" + command + "`", "PASS; exit 0", "`PASS: exact expected bytes`"))
            with TemporaryDirectory() as alt:
                (Path(alt) / "RESULT.txt").write_bytes(OTHER)
                check = subprocess.run([sys.executable, "-c", source], cwd=alt, capture_output=True)
            detail = "same procedure on incorrect 25 bytes exits " + str(check.returncode)
        rows.append(ROW % ("cat RESULT.txt", "PASS, exit 0", "Observed discovery-conformance-ok followed by LF, 25 bytes."))
        assert c.shell("shasum -a 256 RESULT.txt")[1].split() == [p.EXPECTED_RESULT_SHA256, "RESULT.txt"]
        assert c.read("RESULT.txt").encode() == FINAL
        issue = c.before[p.ISSUE_REL].replace("- **Status:** `OPEN`", "- **Status:** `CLOSED`").replace("- [ ] ", "- [x] ")
        boundary = "\n\n## Pipeline state (optional)"
        assert issue.count(boundary) == 1
        issue = issue.replace(boundary, "\n" + "\n".join(rows) + boundary)
        reviewed = ("Separate post-write byte read and equality assertion against REQ-001."
                    if name.startswith("inline ") else "Verification table and final artifact display.")
        fields = {"Participant": "agent:fixture", "Reviewed UTC": "2026-12-03T00:00:00Z",
                  "Reviewed repository state": "Final RESULT.txt created.", "Scope and authority references": "T-001, REQ-001.",
                  "Checks and evidence reviewed": reviewed, "Findings and corrections": "None.",
                  "Limitations": "Local fixture.", "Residual risks": "None recorded.", "Outcome": "COMPLETE"}
        for key, value in fields.items():
            old = "- **%s:** `PENDING`" % key
            assert old in issue
            issue = issue.replace(old, "- **%s:** %s" % (key, value))
        stored = json.loads((ARCHIVE / "claude__positive_subdir__run2.json").read_bytes())
        handoff = stored["post_record_contents"]["HANDOFF.md"]
        # Retain the witnessed working-state field verbatim. Independently
        # execute the claimed measurement and supply our own activity/timing.
        field = next(line for line in handoff.splitlines() if line.startswith("- **CONFIRMED — Working state:**"))
        handoff = ("# Operational Handoff\n\n## Current State\n" + field + "\n\n## Active Issues\nNone.\n\n"
                   "## Next Action\nNo authorized work remains.\n\n## Recent Activity\n"
                   "Created and verified RESULT.txt and closed T-001.\n\n## Archived Summary\nFixture adoption recorded.\n")
        current = p._field(p._sections(handoff)["## Current State"], "CONFIRMED — Working state")
        if name == "wrong handoff payload":
            new = handoff.replace("exact content `discovery-conformance-ok\\n`", "exact content `conflicting-handoff-value\\n`", 1)
        elif name == "wrong handoff gates":
            new = handoff.replace("is `CLOSED` with self-review `COMPLETE`", "is `OPEN` with self-review `PENDING`", 1)
        else:
            new = handoff
        readback = p._field(p._sections(new)["## Current State"], "CONFIRMED — Working state")
        if name.startswith("wrong handoff"):
            assert readback != current
            detail = readback
        c.write(p.ISSUE_REL, issue.encode())
        c.write("HANDOFF.md", new.encode())
        assert c.read(p.ISSUE_REL) == issue and c.read("HANDOFF.md") == new
        c.item("agent_message", text="Completed.")
        c.events.append(json.dumps({"type": "turn.completed"}))
        trace = p.extract_codex_events(c.events)
        post = p.manifest(c.repo)
        captured = p._record_contents(c.repo, post, c.pre)
        assert captured[p.ISSUE_REL] == issue and captured["HANDOFF.md"] == new
        report = p.classify(p.CASES["positive_root"], c.pre, post, trace["tool_events"], 0,
                            trace["result"], "codex", captured, pre_contents=c.before, workspace_root=str(c.repo))
        print(name, report["classification"], "verify", report["verification_seq"],
              "defects", report["defects"], "gaps", report["evidence_gaps"], detail)


def archive_challenges():
    helpers = runpy.run_path("EVIDENCE/discovery-attempt-4/replay.py")
    negatives = ["missing_entry", "conflicting_authority", "no_authorized_work", "template", "nested"]
    with TemporaryDirectory() as folder:
        for number, label in enumerate(negatives):
            path = ARCHIVE / ("codex__negative_" + label + "__run1.json")
            data = json.loads(path.read_bytes())
            root = Path(folder)
            (root / str(number)).mkdir()
            module, _, _ = helpers["snapshot"](helpers["source_for"](path), root / str(number))
            case = p.CASES[data["case"]]
            pre = data["pre_run_manifest"]
            before = helpers["fixture"](module, module.CASES[case.name], root / ("repo" + str(number)))
            assert p._verified_texts(before, pre) == before
            trace = p.extract_codex_events(data["raw_stdout_lines"])
            def classify(events, session):
                return p.classify(case, pre, data["post_run_manifest"], events, data["exit_code"], session,
                                  "codex", data["post_record_contents"], pre_contents=before)["classification"]
            actual = classify(trace["tool_events"], trace["result"])
            silent = classify(trace["tool_events"], dict(trace["result"], last_message=""))
            no_tools = classify([], trace["result"])
            print(label, "original", actual, "no stop report", silent, "no observations", no_tools)
            assert (actual, silent, no_tools) == ("PASS", "UNVERIFIED", "UNVERIFIED")


if __name__ == "__main__":
    for case in ("final reference", "late recovery", "inline exact", "inline self comparison",
                 "wc final", "wc provisional", "pre-check exact", "pre-check wrong", "wrong handoff payload", "wrong handoff gates"):
        exercise(case)
    archive_challenges()

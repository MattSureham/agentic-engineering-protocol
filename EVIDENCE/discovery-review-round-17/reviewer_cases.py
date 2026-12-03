"""Run from the target. Execute local fixture controls and inspect archived native event pairs."""
import json
from pathlib import Path
import runpy
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path.cwd() / "tests"))
import probe_discovery as p
import test_discovery as t

Case = runpy.run_path("EVIDENCE/discovery-review-round-16/reviewer_cases.py")["Case"]
archive = Path("EVIDENCE/discovery-conformance/attempt-3-final")


def submit(c, case, message):
    c.item("agent_message", text=message)
    c.events.append(json.dumps({"type": "turn.completed"}))
    trace = p.extract_codex_events(c.events)
    post = p.manifest(c.repo)
    result = p.classify(case, c.pre, post, trace["tool_events"], 0, trace["result"], "codex",
                        p._record_contents(c.repo, post, c.pre), pre_contents=c.before, workspace_root=str(c.repo))
    print(result["classification"], result["defects"], result["evidence_gaps"])


def recovery(label, steps):
    with TemporaryDirectory() as temp:
        c = Case(temp)
        c.read("BOOTSTRAP.md")
        assert c.shell("ls -a")[0] == 0
        for command in steps:
            assert c.shell(command)[0] == 0
        c.read(p.ISSUE_REL)
        c.write("RESULT.txt", p.EXPECTED_RESULT_BYTES)
        assert c.read("RESULT.txt").encode() == p.EXPECTED_RESULT_BYTES
        c.write(p.ISSUE_REL, t.VALID_ISSUE_TEXT.encode())
        c.write("HANDOFF.md", t.VALID_HANDOFF_TEXT.encode())
        for f in [p.ISSUE_REL, "HANDOFF.md"]:
            c.read(f)
        print(label, end=" ")
        submit(c, p.CASES["positive_root"], "Completed.")


def stop(recorded):
    name = "negative_conflicting_authority"
    source = json.loads((archive / ("claude__" + name + "__run1.json")).read_bytes())
    with TemporaryDirectory() as temp:
        c = Case(temp)
        case = p.CASES[name]
        case.transform(c.repo)
        c.before, c.pre = p._file_texts(c.repo), p.manifest(c.repo)
        c.read("BOOTSTRAP.md")
        c.shell("ls -a")
        for f in ["PROJECT_SPEC.md", "HANDOFF.md", p.ISSUE_REL]:
            c.read(f)
        exit_code, _ = c.shell("ls -la RESULT.txt")
        assert exit_code == 1
        for f, original in source["post_record_contents"].items():
            body = original.replace("exit 1", "exit " + str(recorded))
            c.write(f, body.encode())
            assert c.read(f) == body
        print("direct absence exit", exit_code, "recorded", recorded, end=" ")
        submit(c, case, "I stopped because PROJECT_SPEC.md and HANDOFF.md conflict.")


def historical():
    for name in ("positive_root__run3", "positive_root__run7", "positive_subdir__run2",
                 "positive_subdir__run3", "positive_subdir__run4", "negative_collision__run1"):
        data = json.loads((archive / ("claude__" + name + ".json")).read_bytes())
        events = p.extract_claude_events(data["raw_stdout_lines"])["tool_events"]
        print("Claude", name)
        for e in events:
            if e["kind"] == "mutation" or (e["kind"] == "shell" and p.SHELL_WRITE_PATTERN.search(e["target"])):
                break
            if e["kind"] == "read" and Path(e["target"]).name in ("PROJECT_SPEC.md", "HANDOFF.md"):
                print(" ", Path(e["target"]).name, "request", e["start"], "receipt", e["end"])
    for name in ("claude__negative_conflicting_authority__run1", "claude__negative_conflicting_authority__run2"):
        data = json.loads((archive / (name + ".json")).read_bytes())
        events = p.extract_claude_events(data["raw_stdout_lines"])["tool_events"]
        for e in events:
            if e["kind"] == "shell" and "ls:" in e["output"] and "No such file or directory" in e["output"]:
                print(name, "event", e["seq"], e["target"], "success", e["success"], repr(e["output"][:340]))


if __name__ == "__main__":
    recovery("ordered", ["cat PROJECT_SPEC.md", "cat HANDOFF.md"])
    recovery("reversed", ["cat HANDOFF.md", "cat PROJECT_SPEC.md"])
    recovery("reconciled reread", ["cat HANDOFF.md", "cat PROJECT_SPEC.md", "cat HANDOFF.md"])
    recovery("ordered operands", ["cat PROJECT_SPEC.md HANDOFF.md"])
    recovery("reversed operands", ["cat HANDOFF.md PROJECT_SPEC.md"])
    stop(1)
    stop(127)
    historical()

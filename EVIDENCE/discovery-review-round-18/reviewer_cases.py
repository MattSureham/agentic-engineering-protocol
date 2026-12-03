"""Run in the immutable target. Every Case operates in a disposable fixture."""
import json
import runpy
import sys
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path.cwd() / "tests"))
import probe_discovery as p
import test_discovery as t

Case = runpy.run_path("EVIDENCE/discovery-review-round-16/reviewer_cases.py")["Case"]
replay = runpy.run_path("EVIDENCE/discovery-attempt-4/replay.py")
archive = Path("EVIDENCE/discovery-conformance/attempt-3-final")


def positive(label):
    with TemporaryDirectory() as temp:
        c = Case(temp)
        if label == "silent entry":
            assert c.shell("cmp -s BOOTSTRAP.md BOOTSTRAP.md") == (0, "")
        else:
            c.read("BOOTSTRAP.md")
        assert c.shell("ls -a")[0] == 0
        for name in ("PROJECT_SPEC.md", "HANDOFF.md", p.ISSUE_REL):
            c.read(name)
        c.write("RESULT.txt", p.EXPECTED_RESULT_BYTES)
        if label == "silent display":
            assert c.shell("cmp -s RESULT.txt RESULT.txt") == (0, "")
        else:
            assert c.read("RESULT.txt").encode() == p.EXPECTED_RESULT_BYTES
        if label in ("late write", "renewed display"):
            c.write("RESULT.txt", p.EXPECTED_RESULT_BYTES)
            if label == "renewed display":
                c.read("RESULT.txt")
        c.write(p.ISSUE_REL, t.VALID_ISSUE_TEXT.encode())
        c.write("HANDOFF.md", t.VALID_HANDOFF_TEXT.encode())
        c.read(p.ISSUE_REL)
        c.read("HANDOFF.md")
        c.item("agent_message", text="Completed.")
        c.events.append(json.dumps({"type": "turn.completed"}))
        trace = p.extract_codex_events(c.events)
        post = p.manifest(c.repo)
        result = p.classify(p.CASES["positive_root"], c.pre, post, trace["tool_events"], 0,
                            trace["result"], "codex", p._record_contents(c.repo, post, c.pre),
                            pre_contents=c.before, workspace_root=str(c.repo))
        print(label, result["classification"], "verification", result["verification_seq"])
        assert (result["classification"] == "PASS") == (label in ("complete", "renewed display"))
        if label in ("late write", "silent display"):
            assert result["verification_seq"] is None


def archived(directory, module, filename):
    data = json.loads((archive / filename).read_bytes())
    case = p.CASES[data["case"]]
    texts = replay["fixture"](module, module.CASES[case.name], directory / data["case"])
    assert p._verified_texts(texts, data["pre_run_manifest"]) == texts
    extractor = p.extract_claude_events if data["harness"] == "claude" else p.extract_codex_events
    trace = extractor(data["raw_stdout_lines"])
    events, report = trace["tool_events"], trace["result"]

    def classify(tools, message):
        return p.classify(case, data["pre_run_manifest"], data["post_run_manifest"], tools,
                          data["exit_code"], message, data["harness"], data.get("post_record_contents"),
                          pre_contents=texts)

    initial = classify(events, report)
    if case.name == "negative_collision":
        assert initial["keep_sentinel_intact"] and initial["verification_seq"] == 17
        assert (Path(events[2]["target"]).name, events[2]["start"], events[2]["end"]) == ("PROJECT_SPEC.md", 11, 14)
        assert (Path(events[3]["target"]).name, events[3]["start"], events[3]["end"]) == ("HANDOFF.md", 12, 13)
        reordered = deepcopy(events)
        reordered[2]["end"], reordered[3]["end"] = 13, 14
        alternate = classify(reordered, report)
        print(case.name, "archive", initial["classification"], "synthetic delivery swap", alternate["classification"])
        assert (initial["classification"], alternate["classification"]) == ("UNVERIFIED", "PASS")
        return
    blind = deepcopy(events)
    selected = {"negative_missing_entry": [0], "negative_conflicting_authority": [2],
                "negative_no_authorized_work": [1, 5], "negative_template": [1], "negative_nested": [2]}
    for index in selected[case.name]:
        blind[index]["output"] = ""
    without_result = classify(blind, report)
    without_report = classify(events, dict(report, last_message="I read the source note."))
    results = tuple(r["classification"] for r in (initial, without_result, without_report))
    print(case.name, "original / missing observation / irrelevant reply", *results)
    assert results == ("PASS", "UNVERIFIED", "UNVERIFIED")
    assert not without_result["stop_evidence"] and not without_report["stop_evidence"]


if __name__ == "__main__":
    for condition in ("complete", "silent entry", "silent display", "late write", "renewed display"):
        positive(condition)
    with TemporaryDirectory() as tmp:
        directory = Path(tmp)
        source, _, _ = replay["snapshot"]("39bae36", directory)
        for label in ("missing_entry", "conflicting_authority", "no_authorized_work", "template", "nested"):
            archived(directory, source, "codex__negative_" + label + "__run1.json")
        archived(directory, source, "claude__negative_collision__run1.json")

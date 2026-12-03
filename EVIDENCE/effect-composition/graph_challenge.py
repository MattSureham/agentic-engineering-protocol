"""Independent canonical SELF regression. Usage: python3 graph_challenge.py SOURCE."""
import hashlib
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
src = Path(sys.argv[1]).resolve()
spec = importlib.util.spec_from_file_location("fixture", src / "tests/test_run_pipeline.py")
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)
issue_name = fixture.INTERVENING_ISSUE


def raw_git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root, text=True).strip()


def scenario(name):
    f = fixture.PipelineRepository()
    try:
        record = f.root / issue_name
        f.write_intervening_issue(review="SELF", decision=False)
        (f.root / "EVIDENCE" / "anchor.md").write_text("Fixture evidence\n")
        f.commit("retain draft and evidence directory")
        f.begin()
        fork = f.commit("begin fixture attempt with preapproval draft")
        f.git("branch", "older", fork)
        f.git("branch", "notes", fork)
        f.write_intervening_issue(review="SELF")
        anchor = f.commit("human approves closed canonical SELF")
        f.write_intervening_issue(review="SELF", decision_recorded=anchor)
        f.commit("identify immutable approval")
        f.git("switch", "older")
        (f.root / "EVIDENCE" / "older.md").write_text("Sibling evidence, inherited draft\n")
        older = f.commit("add evidence on first preapproval branch")
        f.git("switch", "notes")
        if name == "inherited_draft_octopus":
            (f.root / "EVIDENCE" / "notes.md").write_text("Another independent piece of evidence\n")
            branch_event = f.commit("add evidence on second preapproval branch")
        elif name == "same_decision_octopus":
            f.write_intervening_issue(review="SELF", decision_recorded=anchor)
            branch_event = f.commit("copy exact approved decision onto concurrent branch")
        elif name == "restored_note_octopus":
            f.write_intervening_issue(review="SELF", decision_recorded=anchor)
            canonical = record.read_text()
            record.write_text(canonical + "\n## Activity history\nHuman recorded a clarification for this decision.\n")
            branch_event = f.commit("record a decision clarification after approval")
            record.write_text(canonical)
            f.commit("restore canonical text on second preapproval branch")
        else:
            raise AssertionError(name)
        notes = f.git("rev-parse", "HEAD")
        f.git("switch", "main")
        f.git("merge", "-s", "ours", "--no-ff", "--no-commit", "older", "notes")
        tip = f.commit("preserve final canonical record in three-parent merge")
        parents = f.git("show", "-s", "--format=%P", tip).split()
        assert len(parents) == 3 and parents[1:] == [older, notes]
        f.add_registry([dict(issue=issue_name, **{"from": fork, "to": tip}, paths=[],
                             recorded_utc="2026-12-03T02:00:00Z", recorded_by="agent:r5-independent")])
        target = f.make_target()
        assert not (f.root / "EVIDENCE" / (record.stem + "-attribution.json")).exists()
        full = f.git("rev-list", anchor + ".." + target).splitlines()
        lineage = f.git("rev-list", "--ancestry-path", anchor + ".." + target).splitlines()
        assert branch_event in full and branch_event not in lineage
        before = fixture.AuthorizedMilestonePipelineTests.snapshot(f.root)
        prior = f.state()
        result = f.submit(target)
        after = fixture.AuthorizedMilestonePipelineTests.snapshot(f.root)
        following = f.state()
        changed = sorted(k for k in set(before) | set(after) if before.get(k) != after.get(k))
        expected = "REFUSED" if name == "restored_note_octopus" else "ADVANCED"
        actual = "REFUSED" if result.returncode else "ADVANCED"
        assert expected == actual, (name,expected,actual,result.stderr)
        if expected == "REFUSED":
            assert not changed and prior == following
            assert "missing independent change attribution" in result.stderr
        else:
            assert following["state"] == "AWAITING_PEER_REVIEW"
        assert prior["base_revision"] == following["base_revision"]
        return dict(case=name,expected=expected,actual=actual,exit=result.returncode,
                    stderr=result.stderr,stdout=result.stdout,parents=parents,observed_commit=branch_event,
                    before_state=prior,after_state=following,before_files=before,after_files=after,
                    changed_files=changed,graph=f.git("log","--format=%H %P %s",fork+".."+target),
                    branch_record=f.git("show",branch_event+":"+issue_name),
                    endpoint_record=f.git("show",target+":"+issue_name),full_history=full,ancestry_path=lineage)
    finally:
        f.cleanup()


checkouts = raw_git(src, "status", "--porcelain")
cases = [scenario(name) for name in ("inherited_draft_octopus","same_decision_octopus","restored_note_octopus")]
assert raw_git(src,"status","--porcelain") == checkouts
print(json.dumps(dict(target=raw_git(src,"rev-parse","HEAD"),cases=cases),indent=2))

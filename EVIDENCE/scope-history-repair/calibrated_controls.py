"""Independent offline attestation controls. Run with ROOT and full TARGET SHA.

The original round-5 controls remain separate from the calibrated fixtures.
Only disposable test repositories receive submissions. The effect oracle reads
Git trees and file contents, independently of the production diff-tree routine.
"""
import argparse
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

FIXTURE = "79d00b74459f0a8dffaf11dcc4c6c1f51ad20538"
NAME = "OTHER/amendment.md"
OLD = "alpah\nteh\n"
ALPHA = "alpha\nteh\n"
BOTH = "alpha\nthe\n"
FOREIGN = "alpha\nteh\nbeta behavior\n"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def node(fixture, revision):
    mode, kind, oid = fixture.git("ls-tree", revision, "--", NAME).split("\t")[0].split()
    assert kind == "blob"
    content = subprocess.check_output(["git", "cat-file", "blob", oid], cwd=fixture.root)
    return mode, oid, content.decode()


def checked_edit(fixture, commit, before, after, basis):
    parents = fixture.git("show", "-s", "--format=%P", commit).split()
    assert len(parents) == 1
    parent = parents[0]
    old_mode, old_blob, left = node(fixture, parent)
    new_mode, new_blob, right = node(fixture, commit)
    assert (left, right) == (before, after)
    return dict(parent=parent, commit=commit, path=NAME, old_mode=old_mode,
                new_mode=new_mode, old_blob=old_blob, new_blob=new_blob,
                change="M", basis=basis)


def octopus(fixture, old, fork):
    for branch in ("cal-a", "cal-b"):
        fixture.git("switch", "-c", branch, fork)
        old.put(fixture, "EVIDENCE/" + branch + ".md", "record\n")
        fixture.commit(branch)
    fixture.git("switch", "main")
    old.put(fixture, "EVIDENCE/cal-main.md", "record\n")
    fixture.commit("main record")
    fixture.git("merge", "--no-ff", "--no-commit", "cal-a", "cal-b")
    tip = fixture.commit("record-only octopus")
    parents = fixture.git("show", "-s", "--format=%P", tip).split()
    assert len(parents) == 3
    for parent in parents:
        changed = fixture.git("diff", "--name-only", parent, tip).splitlines()
        assert changed and all(path.startswith("EVIDENCE/") for path in changed)
        assert node(fixture, parent) == node(fixture, tip)
    return tip, parents


def result_row(result):
    keys = ("case", "expected", "actual", "exit", "state", "stderr",
            "base_preserved", "refusal_no_mutation")
    return {k: result[k] for k in keys}


def calibrated(case, m, old, h):
    f = m.PipelineRepository()
    legacy = case == "historical_positive"
    try:
        old.put(f, NAME, OLD)
        f.commit("fixture starting text")
        f.begin()
        base = f.commit("record running attempt")
        issue = f.root / m.INTERVENING_ISSUE
        f.write_intervening_issue(decision_scope=[NAME])
        decision_basis = "human:fixture-owner approved correcting alpah to alpha in " + NAME + "."
        double = case in ("complete_two_effects", "missing_one_of_two")
        if double:
            decision_basis += " The owner also approved correcting teh to the in the same file."
        text = issue.read_text().replace("human:fixture-owner approved this separate authority record.", decision_basis)
        decision, _, _, _ = h.extract_block(text, m.pipeline, "decision")
        issue.write_text(h.remove_block(text, m.pipeline, "decision") if legacy else text)
        anchor = f.commit("record the specific authorized corrections")
        old.put(f, NAME, ALPHA)
        alpha = f.commit("correct alpah to alpha")
        reviewed = alpha
        if double or case == "foreign_same_file":
            old.put(f, NAME, BOTH if double else FOREIGN)
            reviewed = f.commit("correct teh to the" if double else "separate beta change")
        review_basis = "Reviewed the alpah to alpha correction in " + NAME + "."
        if double:
            review_basis += " Reviewed the teh to the correction in the same file."
        if case == "foreign_same_file":
            review_basis += " The beta behavior belongs to a different request."
        f.add_intervening_review(reviewed, scope=[NAME])
        text = issue.read_text().replace("- **Reviewed immutable state:**",
                                         "- **Scope:** " + review_basis + "\n- **Reviewed immutable state:**")
        review, _, _, _ = h.extract_block(text, m.pipeline, "review")
        issue.write_text(h.remove_block(text, m.pipeline, "review") if legacy else text)
        round_anchor = f.commit("record separate reviewer scope and disposition")
        tip = round_anchor
        if legacy:
            text = issue.read_text()
            for kind, record, revision in (("decision", decision, anchor), ("review", review, round_anchor)):
                begin, end = h.bounds(m.pipeline, kind)
                record["recorded_commit"] = revision
                text += "\n" + begin + "\n```json\n" + json.dumps(record, indent=2) + "\n```\n" + end + "\n"
            issue.write_text(text)
            tip = f.commit("project explicitly authorized and reviewed historical facts")
        parents = []
        if case == "octopus_record_only":
            tip, parents = octopus(f, old, tip)
        effects = [checked_edit(f, alpha, OLD, ALPHA, "Exact alpah to alpha correction.")]
        if double:
            effects.append(checked_edit(f, reviewed, ALPHA, BOTH, "Exact teh to the correction."))
        if case == "missing_one_of_two":
            effects.pop()
        elif case == "wrong_blob":
            effects[0]["new_blob"] = effects[0]["old_blob"]
        assert decision_basis in f.git("show", anchor + ":" + m.INTERVENING_ISSUE)
        assert review_basis in f.git("show", round_anchor + ":" + m.INTERVENING_ISSUE)
        proof = dict(schema="aep-change-attribution/v1", issue=m.INTERVENING_ISSUE,
                     decision_id=decision["decision_id"], decision_anchor=anchor,
                     round_id=review["round_id"], review_anchor=round_anchor,
                     target=reviewed, source=tip, contributors=["agent:fixture-change-author"],
                     reviewer="agent:fixture-attribution-reviewer", recorded_utc=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                     basis=decision_basis + " " + review_basis, effects=effects)
        if case != "missing_proof":
            path = f.root / "EVIDENCE" / (issue.stem + "-attribution.json")
            path.write_text(json.dumps(proof, indent=2) + "\n")
        f.add_registry([dict(old.entry(m, base, tip), paths=[NAME])])
        expected = "REFUSE" if case in ("missing_proof", "wrong_blob", "missing_one_of_two", "foreign_same_file") else "ADVANCE"
        row = result_row(old.finish(m, f, case, expected))
        row.update(decision_anchor=anchor, review_anchor=round_anchor, source=tip,
                   decision_basis=decision_basis, review_basis=review_basis,
                   octopus_parents=parents, submitted_proof=proof if case != "missing_proof" else None)
        return row
    finally:
        f.cleanup()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("target")
    args = parser.parse_args()
    assert re.fullmatch("[0-9a-f]{40}", args.target)
    root = args.root.resolve()
    with tempfile.TemporaryDirectory() as temporary:
        frozen = Path(temporary)
        archive = subprocess.check_output(["git", "archive", args.target], cwd=root)
        subprocess.run(["tar", "-xf", "-", "-C", str(frozen)], input=archive, check=True)
        # Preserve the round-5 fixture constructor even if target tests auto-create proof.
        fixture_path = frozen / "tests/test_run_pipeline.py"
        fixture_path.write_bytes(subprocess.check_output(["git", "show", FIXTURE + ":tests/test_run_pipeline.py"], cwd=root))
        m = load("fixture", fixture_path)
        ev = frozen / "EVIDENCE"
        old = load("old", ev / "scope-attribution-review-round-1/reviewer_checks.py")
        prior = load("prior", ev / "scope-attribution-review-round-2/reviewer_checks.py")
        sys.modules["reviewer_checks"] = load("four", ev / "scope-attribution-review-round-4/reviewer_checks.py")
        h = load("helper", ev / "scope-attribution-review-round-4/hostile_checks.py")
        sys.modules["replay_checks"] = load("replay", ev / "scope-attribution-review-round-5/replay_checks.py")
        fifth = load("fifth", ev / "scope-attribution-review-round-5/adversarial_checks.py")
        raw = [result_row(fifth.run_case(m, old, prior, h, name)) for name in ("native_positive", "legacy_positive")]
        raw.append(result_row(fifth.octopus_migrated(old, prior, m)))
        rows = [calibrated(case, m, old, h) for case in ("native_positive", "historical_positive", "octopus_record_only",
                                "complete_two_effects", "missing_proof", "wrong_blob", "missing_one_of_two", "foreign_same_file")]
        ok = (all(r["actual"] == "REFUSED" and "missing independent change attribution" in r["stderr"] for r in raw)
              and all((r["actual"] == "ADVANCED") == (r["expected"] == "ADVANCE") for r in rows)
              and all(("missing independent change attribution" if r["case"] == "missing_proof"
                       else "does not cover exactly the Git parent-relative changes") in r["stderr"]
                      for r in rows if r["expected"] == "REFUSE")
              and all(r["base_preserved"] and (r["actual"] == "ADVANCED" or r["refusal_no_mutation"]) for r in raw + rows))
        print(json.dumps(dict(target=args.target, fixture=FIXTURE, raw_original_expectations=raw,
                              calibrated=rows, conformance=ok), indent=2))
        return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

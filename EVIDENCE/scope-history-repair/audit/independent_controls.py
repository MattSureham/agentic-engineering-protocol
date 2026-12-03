"""Offline review of a clean checkout; synthetic labels and Git data only."""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()
target = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
assert target == sys.argv[2]


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, root / file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


m = load("audit_fixture", "tests/test_run_pipeline.py")
p = m.pipeline
helpers = load("audit_first", "EVIDENCE/scope-attribution-review-round-1/reviewer_checks.py")


def check(label, operation):
    try:
        value = operation()
        result = {"result": "read", "value": value}
    except p.PipelineError as error:
        result = {"result": "refused", "message": str(error)}
    except (TypeError, ValueError) as error:
        result = {"result": "unexpected exception", "message": str(error)}
    print(json.dumps({"case": label, **result}), flush=True)


print("target", target)
metadata = getattr(p, "_intervening_metadata", p._metadata)
section = "## Metadata\n- **Status:** `OPEN`\n"
check("single current metadata", lambda: metadata(section, "unit"))
check("second unfenced metadata", lambda: metadata(section + section, "unit"))
check("fenced metadata sample before current status",
      lambda: metadata("```md\n" + section + "```\n" + section.replace("OPEN", "REVIEW"), "unit"))
check("owner expressly withdrew prior decision",
      lambda: p._verify_decision_effect("The owner previously approved this record. "
                                        "That approval was revoked.", "unit", "owner decision"))
for field, value in (("recorded_utc", "2026-02-30T09:00:00Z"), ("recorded_by", None)):
    data = m.AuthorizedMilestonePipelineTests.registry_entry("a" * 40, "b" * 40)
    data[field] = value
    block = p.INTERVENING_BEGIN + "\n```json\n" + json.dumps({
        "schema": p.INTERVENING_SCHEMA, "entries": [data]}) + "\n```\n" + p.INTERVENING_END
    check("invalid registry " + field, lambda: p._parse_intervening_registry(block, "unit"))


def branch_control(edit_issue):
    case = "side branch changes issue note" if edit_issue else "side branch changes only evidence"
    tests = m.AuthorizedMilestonePipelineTests()
    try:
        f, base, reviewed, source = tests.intervening_fixture()
        path = f.root / m.INTERVENING_ISSUE
        f.record_fixture_attribution(base, source, ["OTHER/amendment.md"])
        f.commit("save independently inspected source")
        f.git("switch", "-c", "documentation-side", reviewed)
        if edit_issue:
            with path.open("a") as stream:
                stream.write("\nAdditional documentation note.\n")
        else:
            (f.root / "EVIDENCE").mkdir(exist_ok=True)
            (f.root / "EVIDENCE" / "note.txt").write_text("Documentation note.\n")
        side = f.commit("add a concurrent documentation note")
        f.git("switch", "main")
        f.git("merge", "--no-ff", "-s", "ours", "documentation-side", "-m", "combine histories with current records")
        tip = f.git("rev-parse", "HEAD")
        full = f.git("rev-list", source + ".." + tip).splitlines()
        descended = f.git("rev-list", "--ancestry-path", source + ".." + tip).splitlines()
        f.add_registry([tests.registry_entry(base, tip)])
        result = helpers.finish(m, f, case, "REFUSE" if edit_issue else "ADVANCE")
        result = {k: result[k] for k in ("case", "expected", "actual", "base_preserved", "refusal_no_mutation", "stderr")}
        result.update(side_in_full=side in full, side_in_ancestry_path=side in descended)
        print(json.dumps(result), flush=True)
    finally:
        tests.doCleanups()


branch_control(False)
branch_control(True)


def parent_effect_control():
    f = m.PipelineRepository()
    try:
        names = ["notes/left.txt", "notes/right notes.txt", "notes/renamed.txt"]
        (f.root / "notes").mkdir()
        for name in names[:2]:
            (f.root / name).write_text("original\n")
        start = f.commit("two original documents")
        f.git("switch", "-c", "left")
        (f.root / names[0]).write_text("left edit\n")
        left = f.commit("edit left document")
        f.git("switch", "main")
        (f.root / names[1]).chmod(0o755)
        right = f.commit("change right mode")
        f.git("merge", "--no-ff", "left", "-m", "retain both documents")
        merge = f.git("rev-parse", "HEAD")
        (f.root / names[0]).rename(f.root / names[2])
        rename = f.commit("rename left document")
        expected = set()
        touches = {name: [] for name in names}
        for revision in [left, right, merge, rename]:
            for parent in f.git("show", "-s", "--format=%P", revision).split():
                for name in names:
                    old = f.git("ls-tree", parent, "--", name)
                    new = f.git("ls-tree", revision, "--", name)
                    if old == new:
                        continue
                    def entry(row):
                        return (row.split()[0], row.split()[2]) if row else ("000000", "0" * 40)
                    (om, ob), (nm, nb) = entry(old), entry(new)
                    kind = "M" if old and new else ("D" if old else "A")
                    expected.add((parent, revision, name, ob, nb, om, nm, kind))
                    touches[name].append(revision)
        actual = p._git_effects(f.root, touches)
        print(json.dumps(dict(case="merge, mode and rename parent effects", expected=len(expected),
                              actual=len(actual), equal=expected == actual, merge_parents=len({
                                  row[0] for row in actual if row[1] == merge}),
                              changes=sorted(row[-1] for row in actual),
                              base=start)), flush=True)
    finally:
        f.cleanup()


parent_effect_control()


def self_control(variant):
    tests = m.AuthorizedMilestonePipelineTests()
    try:
        f = tests.fixture()
        f.begin()
        base = f.git("rev-parse", "HEAD")
        f.write_intervening_issue(review="SELF")
        issue = f.root / m.INTERVENING_ISSUE
        tip = f.commit("establish record-only owner decision")
        if variant == "withdrawn":
            original = issue.read_text()
            text = original.replace("approved this separate authority record.",
                                    "approved this separate authority record. That approval was revoked.")
            issue.write_text(text)
            f.commit("record withdrawal")
            issue.write_text(original)
            tip = f.commit("restore original fixture text")
        if variant == "appended record":
            with issue.open("a") as stream:
                stream.write("\n## Activity history\n\n2026-08-14T03:12:00Z — "
                             "human:fixture-owner recorded a new qualification for this decision.\n")
            tip = f.commit("append owner qualification while preserving earlier decision text")
        f.add_registry([tests.registry_entry(base, tip, paths=[])])
        result = helpers.finish(m, f, "SELF " + variant, "ADVANCE" if variant == "canonical" else "REFUSE")
        print(json.dumps({k: result[k] for k in ("case", "expected", "actual", "exit", "stderr",
                                                 "base_preserved", "refusal_no_mutation")}), flush=True)
    finally:
        tests.doCleanups()


self_control("canonical")
self_control("withdrawn")

self_control("appended record")

"""Offline exhibit: bind the two same-path edits to distinct Git effects."""
import sys
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / "EVIDENCE/scope-attribution-review-round-5"))
import adversarial_checks as cases
from replay_checks import module_at

target = sys.argv[1]
prior = module_at("prior", root / "EVIDENCE/scope-attribution-review-round-2/reviewer_checks.py")


def effects(fixture, revision, path):
    parents = fixture.git("show", "-s", "--format=%P", revision).split()
    return {(parent, revision, path, fixture.git("diff-tree", "-r", "--raw", "--no-abbrev", parent, revision, "--", path))
            for parent in parents}


def check(module, fixture, case, expected, details):
    # Synthetic independent adjudication, supplied only for this design probe.
    attested = effects(fixture, details["authorized_change"], cases.SHARED)
    foreign = effects(fixture, details["foreign_commit"], cases.SHARED)
    assert attested and foreign and attested.isdisjoint(foreign)
    print("accepted effect", attested)
    print("uncovered effect", foreign)
    assert not (attested | foreign) <= attested


with tempfile.TemporaryDirectory() as work:
    frozen = Path(work)
    module = prior.extract(root, target, frozen)
    old = module_at("first", frozen / "EVIDENCE/scope-attribution-review-round-1/reviewer_checks.py")
    sys.modules["reviewer_checks"] = module_at("four", frozen / "EVIDENCE/scope-attribution-review-round-4/reviewer_checks.py")
    helpers = module_at("helpers", frozen / "EVIDENCE/scope-attribution-review-round-4/hostile_checks.py")
    old.finish = check
    cases.run_case(module, old, prior, helpers, "same_path_foreign_effect")

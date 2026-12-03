import json, sys, tempfile, importlib.util
from pathlib import Path

root = Path(sys.argv[1]).resolve()
sha = sys.argv[2]
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

prior = load("second", root / "EVIDENCE/scope-attribution-review-round-2/reviewer_checks.py")
prior.TARGET = sha
with tempfile.TemporaryDirectory() as extract:
    frozen = Path(extract)
    module = prior.extract(root, sha, frozen)
    case = prior.real_case(root, module)
    print("A/B", json.dumps({k:case[k] for k in ["candidate","base","all_parent_oracle_agrees","unchanged_contract","unchanged_machine_state","uncovered","entry_removal_uncovered","hypothetical_AGENTS_supported_by_existing_entries"]}), flush=True)
    print("support_counts", [len(row["support"]) for row in case["paths"]], flush=True)
    old = load("first", frozen / "EVIDENCE/scope-attribution-review-round-1/reviewer_checks.py")
    for name, excluded in [("control","OTHER/backup.txt"),("exact-path-prefix","OTHER/amendment.md.bak")]:
        fixture = module.PipelineRepository()
        try:
            fixture.begin()
            base = fixture.commit("record running attempt")
            allowed = ["OTHER/amendment.md"]
            fixture.write_intervening_issue(decision_scope=allowed)
            issue = fixture.root / module.INTERVENING_ISSUE
            issue.write_text(issue.read_text().replace("approved this separate authority record.", "approved OTHER/amendment.md. The separate file " + excluded + " is excluded."))
            fixture.commit("record bounded human decision")
            old.put(fixture, allowed[0], "approved correction\n")
            reviewed = fixture.commit("apply approved correction")
            fixture.add_intervening_review(reviewed, scope=allowed)
            tip = fixture.commit("record independent approval")
            entry = dict(old.entry(module, base, tip), paths=allowed)
            fixture.add_registry([entry])
            result = old.finish(module,fixture,name,"ADVANCE")
            print(name, json.dumps({k:result[k] for k in ["actual","exit","state","stderr","base_preserved","refusal_no_mutation"]}), flush=True)
        finally:
            fixture.cleanup()

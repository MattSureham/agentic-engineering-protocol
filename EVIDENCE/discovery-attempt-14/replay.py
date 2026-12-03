"""Rebuild the complete offline ledger; store the changes from the preceding receipt."""
import argparse
import collections
import hashlib
import json
from pathlib import Path
import runpy
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipt", type=Path)
    parser.add_argument("--full", type=Path, help="also write every evaluated session row")
    args = parser.parse_args()
    evidence = Path(__file__).resolve().parents[1]
    source = evidence / "discovery-attempt-6/replay-results.json"
    baseline = json.loads(source.read_text())
    prior = {r["record"]: r for r in baseline["records"]}
    for row in prior.values():
        row.pop("previous_v5")
    for version in range(7, 14):
        previous_receipt = evidence / ("discovery-attempt-%d/receipt.json" % version)
        previous = json.loads(previous_receipt.read_text())
        for change in previous["changes"]:
            prior[change["record"]].update(change["fields"])
        previous_bytes = (json.dumps(list(prior.values()), ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()
        assert hashlib.sha256(previous_bytes).hexdigest() == previous["rows_sha256"]
    helpers = runpy.run_path(str(evidence / "discovery-attempt-4/replay.py"))
    with tempfile.TemporaryDirectory(prefix="aep-replay-") as folder:
        rows = helpers["replay"](Path(folder))
    assert {r["record"] for r in rows} == set(prior)
    changes = []
    for row in rows:
        old = prior[row["record"]]
        assert row["record_sha256"] == old["record_sha256"]
        changed = {k: v for k, v in row.items() if k not in old or old[k] != v}
        if changed:
            changes.append(dict(record=row["record"], fields=changed))
    full = json.dumps(rows, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    if args.full:
        args.full.write_text(full)
    report = dict(evaluator="aep-discovery-probe/v14", participant="agent:Codex-discovery-r2-attempt4",
                  evaluator_sha256=helpers["digest"](Path(helpers["probe"].__file__).read_bytes()),
                  prior_receipt_sha256=helpers["digest"](previous_receipt.read_bytes()),
                  rows_sha256=hashlib.sha256(full.encode()).hexdigest(), records=len(rows),
                  counts=dict(collections.Counter(r["result"] for r in rows)), changes=changes)
    args.receipt.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(report["counts"])


if __name__ == "__main__":
    main()

"""Replay the same 152 original session records and compare against the immutable v5 ledger."""
import argparse
import collections
import json
from pathlib import Path
import runpy
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    output = parser.parse_args().output
    evidence = Path(__file__).resolve().parents[1]
    previous = json.loads((evidence / "discovery-attempt-5/replay-results.json").read_text())
    functions = runpy.run_path(str(evidence / "discovery-attempt-4/replay.py"))
    with tempfile.TemporaryDirectory(prefix="aep-discovery-v6-") as directory:
        rows = functions["replay"](Path(directory))
    prior = {row["record"]: row for row in previous["records"]}
    assert set(prior) == {row["record"] for row in rows}
    for row in rows:
        old = prior[row["record"]]
        assert old["record_sha256"] == row["record_sha256"]
        row["previous_v5"] = old["result"]
    result = dict(evaluator="aep-discovery-probe/v6", reclassified_by="agent:Codex-discovery-r2-attempt4",
                  evaluator_sha256=functions["digest"](Path(functions["probe"].__file__).read_bytes()),
                  previous_evaluator_sha256=previous["evaluator_sha256"],
                  counts=dict(collections.Counter(row["result"] for row in rows)), records=rows)
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(result["counts"])


if __name__ == "__main__":
    main()

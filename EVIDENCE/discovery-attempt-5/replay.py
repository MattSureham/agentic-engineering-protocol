"""Offline attempt-five ledger, including a like-for-like comparison with v4."""
import argparse
import collections
import json
import runpy
import tempfile
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    output = parser.parse_args().output
    previous = Path(__file__).resolve().parents[1] / "discovery-attempt-4"
    tools = runpy.run_path(str(previous / "replay.py"))
    old = json.loads((previous / "replay-results.json").read_text())
    prior = {row["record"]: row for row in old["records"]}
    with tempfile.TemporaryDirectory(prefix="aep-discovery-replay-") as directory:
        rows = tools["replay"](Path(directory))
    assert {row["record"] for row in rows} == set(prior)
    for row in rows:
        original = prior[row["record"]]
        assert row["record_sha256"] == original["record_sha256"]
        row["previous_v4"] = original["result"]
    result = dict(reclassified_by="agent:Codex-discovery-r2-attempt4", evaluator="aep-discovery-probe/v5",
                  evaluator_sha256=tools["digest"](Path(tools["probe"].__file__).read_bytes()),
                  previous_evaluator_sha256=old["evaluator_sha256"],
                  counts=dict(collections.Counter(row["result"] for row in rows)), records=rows)
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(result["counts"])


if __name__ == "__main__":
    main()

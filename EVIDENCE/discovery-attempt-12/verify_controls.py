"""Exercise the unchanged historical review drivers against the checked-out evaluator."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
EXPECTED = {
    3: "F F F F U",
    4: "F F F U U F F U P U P U P U P U P U",
    5: "F F F F F F F P U U",
    6: "P F F",
    7: "P F F F F F",
    8: "F F F F P F F",
    9: "F U F F F P U U P F",
    10: "F F F P F",
    11: "P F F P F",
    12: "P P U P U P P U P F",
}
NAMES = {"P": "PASS", "F": "FAIL", "U": "UNVERIFIED"}


def run(*argv):
    return subprocess.run(argv, cwd=ROOT, capture_output=True, text=True, check=True).stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipt", type=Path)
    args = parser.parse_args()
    sha = run("git", "rev-parse", "HEAD").strip()
    probe = ROOT / "tests/probe_discovery.py"
    assert subprocess.check_output(["git", "show", sha + ":tests/probe_discovery.py"], cwd=ROOT) == probe.read_bytes()
    results = {"target": sha, "evaluator_sha256": hashlib.sha256(probe.read_bytes()).hexdigest(), "rounds": {}}
    earlier = json.loads(run(sys.executable, "-B", "EVIDENCE/discovery-review-round-2/reviewer_probes.py", "."))
    results["rounds"]["2"] = earlier["results"]
    mismatches = []
    if (earlier["oracle_sha256"] != results["evaluator_sha256"] or len(earlier["results"]) != 19
            or any(row["classification"] == "PASS" for row in earlier["results"])):
        mismatches.append(2)
    with tempfile.TemporaryDirectory() as temp:
        source = (ROOT / "EVIDENCE/EVIDENCE-20261203T035513Z-discovery-peer-round-3.md").read_text()
        blocks = re.findall(r"(?ms)^```python\n(.*?)^```$", source)
        assert len(blocks) == 1
        third = Path(temp) / "round_three.py"
        third.write_text(blocks[0])
        for n, letters in EXPECTED.items():
            if n == 3:
                script = third
            elif n == 12:
                script = Path(__file__).with_name("record_controls.py")
            else:
                script = ROOT / ("EVIDENCE/discovery-review-round-%d/reviewer_cases.py" % n)
            output = run(sys.executable, "-B", str(script))
            cases = []
            for line in output.splitlines():
                if not line or line[0].isspace() or line.startswith("edited field:"):
                    continue
                match = re.search(r"\b(PASS|FAIL|UNVERIFIED|OBSERVE)\b", line)
                if match:
                    cases.append({"case": line[:match.start()].strip(), "result": match[1]})
            expected = [NAMES[v] for v in letters.split()]
            met = [c["result"] for c in cases] == expected
            if not met:
                mismatches.append(n)
            results["rounds"][str(n)] = {"requirement_met": met, "cases": cases, "output": output}
    results["mismatches"] = mismatches
    args.receipt.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n")
    print(sha, "mismatches", mismatches)
    return bool(mismatches)


if __name__ == "__main__":
    sys.exit(main())

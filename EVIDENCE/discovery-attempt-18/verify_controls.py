"""Run the historical controls and the original round-17 filesystem driver at HEAD."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipt", type=Path)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as folder:
        prior = Path(folder) / "controls.json"
        subprocess.run([sys.executable, "-B", "EVIDENCE/discovery-attempt-17/verify_controls.py", str(prior)],
                       cwd=ROOT, check=True)
        report = json.loads(prior.read_bytes())
    original = subprocess.check_output([sys.executable, "-B", "EVIDENCE/discovery-review-round-17/reviewer_cases.py"],
                                       cwd=ROOT, text=True)
    expected = {"ordered": "PASS", "reversed": "FAIL", "reconciled reread": "PASS",
                "ordered operands": "PASS", "reversed operands": "FAIL",
                "direct absence exit 1 recorded 1": "PASS", "direct absence exit 1 recorded 127": "FAIL"}
    cases = []
    for line in original.splitlines():
        match = re.fullmatch(r"(.+?) (PASS|FAIL|UNVERIFIED) (.+)", line)
        if match:
            cases.append(dict(case=match[1], actual=match[2], detail=match[3],
                              requirement_met=expected.get(match[1]) == match[2]))
    met = [c["case"] for c in cases] == list(expected) and all(c["requirement_met"] for c in cases)
    report["groups"]["round 17"] = dict(requirement_met=met, cases=cases)
    if not met:
        report["mismatches"].append("round 17")
    report["cases"] += len(cases)
    args.receipt.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    print(report["target"], report["cases"], "mismatches", report["mismatches"])
    return bool(report["mismatches"])


if __name__ == "__main__":
    sys.exit(main())

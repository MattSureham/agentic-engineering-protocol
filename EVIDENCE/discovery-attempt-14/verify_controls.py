"""Run the retained driver suite and the six independent round-13 paired inputs."""
import argparse
import hashlib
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
    with tempfile.TemporaryDirectory() as directory:
        prior = Path(directory) / "controls.json"
        subprocess.run([sys.executable, "-B", "EVIDENCE/discovery-attempt-13/verify_controls.py", str(prior)],
                       cwd=ROOT, check=True)
        report = json.loads(prior.read_bytes())
    script = ROOT / "EVIDENCE/discovery-review-round-13/reviewer_cases.py"
    output = subprocess.check_output([sys.executable, "-B", str(script)], cwd=ROOT, text=True)
    actual = re.findall(r"^.*? (PASS|FAIL|UNVERIFIED|OBSERVE) defects ", output, re.M)
    expected = ["PASS", "FAIL", "PASS", "PASS", "UNVERIFIED", "FAIL"]
    met = actual == expected
    report["rounds"]["independent round 13"] = dict(expected=expected, actual=actual, requirement_met=met,
        output=output, source_sha256=hashlib.sha256(script.read_bytes()).hexdigest())
    if not met:
        report["mismatches"].append("independent round 13")
    args.receipt.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(report["target"], "mismatches", report["mismatches"])
    return bool(report["mismatches"]) or not all(group["requirement_met"] for group in report["rounds"].values())


if __name__ == "__main__":
    sys.exit(main())

"""Run all retained independent inputs on the checked-out target, including round 12."""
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
        previous = Path(directory) / "controls.json"
        subprocess.run([sys.executable, "-B", "EVIDENCE/discovery-attempt-12/verify_controls.py", str(previous)],
                       cwd=ROOT, check=True)
        old = json.loads(previous.read_bytes())
    rows = old["rounds"]["2"]
    met = (len(rows) == 19 and sum(row["classification"] == "FAIL" for row in rows) == 12 and
           sum(row["classification"] == "UNVERIFIED" for row in rows) == 7)
    if not met:
        old["mismatches"].append("adverse round 2")
    old["rounds"]["2"] = {"cases": rows, "requirement_met": met}
    script = ROOT / "EVIDENCE/discovery-review-round-12/reviewer_cases.py"
    output = subprocess.check_output([sys.executable, "-B", str(script)], cwd=ROOT, text=True)
    expected = ["PASS", "FAIL", "FAIL"]
    actual = re.findall(r"^.*? (PASS|FAIL|UNVERIFIED|OBSERVE) defects ", output, re.M)
    met = actual == expected
    if not met:
        old["mismatches"].append("independent round 12")
    old["rounds"]["independent round 12"] = dict(expected=expected, actual=actual, requirement_met=met,
        output=output, source_sha256=hashlib.sha256(script.read_bytes()).hexdigest())
    # Keep one compact certificate for this SHA. All full outputs can be reproduced.
    for group in old["rounds"].values():
        if "cases" in group:
            group["count"] = len(group["cases"])
            del group["cases"]
            group.pop("output", None)
    args.receipt.write_text(json.dumps(old, ensure_ascii=False, indent=2) + "\n")
    print(old["target"], "mismatches", old["mismatches"])
    return bool(old["mismatches"]) or not all(group["requirement_met"] for group in old["rounds"].values())


if __name__ == "__main__":
    sys.exit(main())

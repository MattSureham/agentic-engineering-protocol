"""Verify the existing controls and every independent round-16 paired observation."""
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
    with tempfile.TemporaryDirectory() as directory:
        previous = Path(directory) / "controls.json"
        subprocess.run([sys.executable, "-B", "EVIDENCE/discovery-attempt-16/verify_controls.py", str(previous)],
                       check=True, cwd=ROOT)
        report = json.loads(previous.read_bytes())
    raw = subprocess.check_output([sys.executable, "-B", "EVIDENCE/discovery-review-round-16/reviewer_cases.py"],
                                  text=True, cwd=ROOT)
    expected = [
        ("final reference", "PASS"), ("late recovery", "FAIL"), ("inline exact", "PASS"),
        ("inline self comparison", "FAIL"), ("wc final", "PASS"), ("wc provisional", "UNVERIFIED"),
        ("pre-check exact", "PASS"), ("pre-check wrong", "FAIL"), ("wrong handoff payload", "FAIL"),
        ("wrong handoff gates", "FAIL"),
    ]
    cases = []
    for line in raw.splitlines():
        if " verify " in line:
            match = re.fullmatch(r"(.+?) (PASS|FAIL|UNVERIFIED) verify (.+)", line)
            assert match, line
            cases.append(dict(case=match[1], actual=match[2], detail=match[3]))
        else:
            match = re.fullmatch(r"(\w+) original (\w+) no stop report (\w+) no observations (\w+)", line)
            assert match, line
            for i, suffix in enumerate(("original", "no stop report", "no observations"), start=2):
                cases.append(dict(case=match[1] + " " + suffix, actual=match[i]))
    for label in ("missing_entry", "conflicting_authority", "no_authorized_work", "template", "nested"):
        expected.extend(((label + " original", "PASS"), (label + " no stop report", "UNVERIFIED"),
                         (label + " no observations", "UNVERIFIED")))
    for i, case in enumerate(cases):
        case["requirement_met"] = i < len(expected) and (case["case"], case["actual"]) == expected[i]
    met = len(cases) == len(expected) and all(c["requirement_met"] for c in cases)
    report["groups"]["round 16"] = dict(requirement_met=met, cases=cases)
    report["cases"] += len(cases)
    if not met:
        report["mismatches"].append("round 16")
    args.receipt.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    print(report["target"], report["cases"], "mismatches", report["mismatches"])
    return bool(report["mismatches"])


if __name__ == "__main__":
    sys.exit(main())

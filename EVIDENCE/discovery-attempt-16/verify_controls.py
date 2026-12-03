"""Evaluate the original independent drivers and both versions of the closure control."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import runpy
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
WORDS = {"P": "PASS", "F": "FAIL", "U": "UNVERIFIED"}
EXPECTED = {
    3: "FFFFU", 4: "FFFUUFFUPUPUPUPUPU", 5: "FFFFFFFPUU", 6: "PFF",
    7: "PFFFFF", 8: "FFFFPFF", 9: "FUFFFPUUPF", 10: "FFFPF", 11: "PFFPF",
    12: "PFF", 13: "PFPPUF", 14: "PFF", 15: "PPPFPFFF",
}
NAMES = ["complete", "record only", "late rewrite", "late reread", "wildcard rewrite",
         "wildcard reread", "displayed note", "path-only note", "collision", "wrong command"]
VERDICTS = re.compile(r"\b(PASS|FAIL|UNVERIFIED|OBSERVE)\b")


def run(*argv):
    return subprocess.check_output(argv, cwd=ROOT, text=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipt", type=Path)
    args = parser.parse_args()
    target = run("git", "rev-parse", "HEAD").strip()
    evaluator = (ROOT / "tests/probe_discovery.py").read_bytes()
    assert subprocess.check_output(["git", "show", target + ":tests/probe_discovery.py"], cwd=ROOT) == evaluator
    report = {"target": target, "evaluator_sha256": hashlib.sha256(evaluator).hexdigest(), "groups": {}, "mismatches": []}

    def record(name, cases, wanted):
        met = [c["actual"] for c in cases] == wanted
        for i, row in enumerate(cases):
            row["requirement_met"] = i < len(wanted) and row["actual"] == wanted[i]
        report["groups"][name] = dict(cases=cases, requirement_met=met)
        if not met:
            report["mismatches"].append(name)

    evidence = ROOT / "EVIDENCE"
    earlier = json.loads(run(sys.executable, "-B", str(evidence / "discovery-review-round-2/reviewer_probes.py"), "."))
    assert earlier["oracle_sha256"] == report["evaluator_sha256"]
    baseline = json.loads((evidence / "discovery-attempt-12/control-results.json").read_text())["rounds"]["2"]
    cases = [{"case": r["name"], "actual": r["classification"]} for r in earlier["results"]]
    assert [c["case"] for c in cases] == [r["name"] for r in baseline]
    record("round 2", cases, [r["classification"] for r in baseline])

    with tempfile.TemporaryDirectory() as tmp:
        third = Path(tmp) / "review.py"
        blocks = re.findall(r"(?ms)^```python\n(.*?)^```$", (evidence / "EVIDENCE-20261203T035513Z-discovery-peer-round-3.md").read_text())
        assert len(blocks) == 1
        third.write_text(blocks[0])
        for n, outcomes in EXPECTED.items():
            script = third if n == 3 else evidence / ("discovery-review-round-%d/reviewer_cases.py" % n)
            lines = run(sys.executable, "-B", str(script)).splitlines()
            cases = []
            for line in lines:
                if not line or line[0].isspace() or line.startswith("edited field:"):
                    continue
                match = VERDICTS.search(line)
                if match:
                    cases.append({"case": line[:match.start()].strip(), "actual": match[1], "detail": line[match.end():].strip()})
            record("round %d" % n, cases, [WORDS[c] for c in outcomes])
    for name, exercise, outcomes in (
        ("original attempt 12 fixtures", runpy.run_path(str(evidence / "discovery-attempt-12/record_controls.py"))["exercise"], "FFFFFFFFFF"),
        ("completed-checklist fixtures", runpy.run_path(str(Path(__file__).with_name("record_controls.py")))["controls"](), "PPUPUPPUPF"),
    ):
        cases = []
        for case in NAMES:
            verdict, seq, defects, gaps = exercise(case)
            cases.append(dict(case=case, actual=verdict, verification_seq=seq, defects=defects, evidence_gaps=gaps))
        record(name, cases, [WORDS[c] for c in outcomes])
    report["cases"] = sum(len(group["cases"]) for group in report["groups"].values())
    args.receipt.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(target, report["cases"], "mismatches", report["mismatches"])
    return bool(report["mismatches"])


if __name__ == "__main__":
    sys.exit(main())

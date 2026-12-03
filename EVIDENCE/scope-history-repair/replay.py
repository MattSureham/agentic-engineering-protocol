"""Run retained scenarios using code extracted from an explicit commit."""
import argparse
import re
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / "EVIDENCE/scope-attribution-review-round-5"))
from replay_checks import module_at

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("revision")
parser.add_argument("group", choices=["adversarial", "baseline", "hostile"])
args = parser.parse_args()
if not re.fullmatch("[a-f0-9]{40}", args.revision):
    parser.error("supply a full immutable commit")
subprocess.run(["git", "cat-file", "-e", args.revision + "^{commit}"], cwd=root, check=True)
four = root / "EVIDENCE/scope-attribution-review-round-4"
baseline = module_at("reviewer_checks", four / "reviewer_checks.py")
baseline.TARGET = args.revision
sys.modules["reviewer_checks"] = baseline
if args.group == "baseline":
    runner = baseline
elif args.group == "hostile":
    runner = module_at("hostile", four / "hostile_checks.py")
else:
    runner = module_at("adversarial", root / "EVIDENCE/scope-attribution-review-round-5/adversarial_checks.py")
runner.TARGET = args.revision
sys.argv = [sys.argv[0], str(root)] + (["--baseline"] if args.group == "baseline" else [])
runner.main()

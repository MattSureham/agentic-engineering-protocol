"""Compare the discovery receipts against independent recursive trees on each Git parent.

Usage: python3 real_coverage.py FULL_REGISTRATION_COMMIT
Run in a checkout containing the original discovery attempt and all receipts.
"""
import hashlib
import json
from collections import Counter, defaultdict
from functools import lru_cache
import re
import subprocess
import sys
from pathlib import PurePosixPath


def git(*args):
    return subprocess.check_output(["git", *args])


def blocks(commit, path):
    text = git("show", commit + ":" + path).decode()
    return [json.loads(b) for b in re.findall(r"```json\s*(\{.*?\})\s*```", text, re.S)]


@lru_cache(maxsize=256)
def tree(commit):
    files = {}
    for row in git("ls-tree", "-rz", "--full-tree", commit).split(b"\0")[:-1]:
        header, name = row.split(b"\t", 1)
        mode, _, obj = header.decode().split()
        files[name.decode()] = (mode, obj)
    return files


def main(target):
    assert git("rev-parse", target).decode().strip() == target
    milestone_id = "MILESTONE-20260918T064510Z-prompt-independent-discovery-v1"

    def contract(commit):
        return next(m for b in blocks(commit, "PROJECT_SPEC.md") for m in b.get("milestones", [])
                    if m.get("id", m.get("milestone_id", "")) == milestone_id)

    accepted = contract(target)
    issue_blocks = blocks(target, accepted["issue"])
    state = next(b for b in issue_blocks if "base_revision" in b)
    entries = next(b["entries"] for b in issue_blocks if "entries" in b)
    base = state["base_revision"]
    assert state["attempt"] == 3 and accepted == contract(base)
    canonical = json.dumps(accepted, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    assert state["authority_digest"] == digest
    allowed = accepted["allowed_paths"]
    facts = set()
    absent = ("000000", "0" * 40)
    for record in git("rev-list", "--parents", base + ".." + target).decode().splitlines():
        commit, *parents = record.split()
        for parent in parents:
            before, after = tree(parent), tree(commit)
            for name in set(before) | set(after):
                if any(name == a or (a.endswith("/") and name.startswith(a)) for a in allowed):
                    continue
                old_mode, old = before.get(name, absent)
                new_mode, new = after.get(name, absent)
                if (old_mode, old) == (new_mode, new):
                    continue
                change = ("A" if name not in before else "D" if name not in after else
                          "T" if old_mode[:2] != new_mode[:2] else "M")
                facts.add((parent, commit, name, old, new, old_mode, new_mode, change))

    fields = "parent commit path old_blob new_blob old_mode new_mode change".split()
    owners = defaultdict(list)
    for entry in entries:
        issue = entry["issue"]
        ordinary = entry.get("assessment") == "accepted-requirement/v1"
        suffix = "-requirement-effects.json" if ordinary else "-attribution.json"
        evidence = "EVIDENCE/" + PurePosixPath(issue).stem + suffix
        receipt = json.loads(git("show", target + ":" + evidence))
        window = set(git("rev-list", entry["from"] + ".." + entry["to"]).decode().splitlines())
        for effect in receipt["effects"]:
            key = tuple(effect[f] for f in fields)
            assert key in facts and key[1] in window
            owners[key].append(issue)
        # The native independently reviewed class also owns its administrative
        # issue effects within the original registered range.
        if not ordinary and receipt.get("round_id"):
            for key in facts:
                if key[1] in window and key[2] == issue:
                    owners[key].append(issue)

    missing = sorted(facts - set(owners))
    duplicate = sorted(k for k, labels in owners.items() if len(labels) != 1)
    result = dict(target=target, base=base, digest=digest, attempt=state["attempt"],
                  total_outside_effects=len(facts),
                  owners_per_path={n: dict(Counter(label for key, labels in owners.items() if key[2] == n
                                                    for label in labels))
                                   for n in sorted(set(k[2] for k in facts))},
                  missing=missing, duplicate=duplicate)
    print(json.dumps(result, indent=2))
    return 1 if missing or duplicate else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))

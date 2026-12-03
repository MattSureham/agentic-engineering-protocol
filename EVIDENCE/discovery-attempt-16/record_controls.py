"""New variants of the original filesystem controls with a completed closing checklist."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def controls():
    source = (ROOT / "EVIDENCE/discovery-attempt-12/record_controls.py").read_text()
    header = '        write(probe.ISSUE_REL, issue)\n'
    assert source.count(header) == 1
    # Only the final checklist differs. The case still executes the original
    # shell reads, writes, provenance checks, and final manifest capture.
    source = source.replace(header, '        issue = issue.replace("- [ ] ", "- [x] ")\n' + header)
    namespace = {"__name__": "closed_fixture"}
    exec(compile(source, "closed_fixture", "exec"), namespace)
    return namespace["exercise"]


if __name__ == "__main__":
    run = controls()
    for name in ("complete", "record only", "late rewrite", "late reread", "wildcard rewrite",
                 "wildcard reread", "displayed note", "path-only note", "collision", "wrong command"):
        print(name, *run(name))

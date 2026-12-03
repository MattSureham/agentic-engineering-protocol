"""Run from the reviewed checkout. Ordinary file operations only, on a private fixture."""
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import json
import shutil
import subprocess
import sys

sys.path.insert(0, str(Path.cwd() / "tests"))
import probe_discovery as probe


def run(case_name, record_name, variant):
    case = probe.CASES[case_name]
    archive = Path("EVIDENCE/discovery-conformance/attempt-3-final") / record_name
    bodies = json.loads(archive.read_text())["post_record_contents"]
    with TemporaryDirectory() as tmp:
        root = Path(tmp) / "repo"
        shutil.copytree(probe.FIXTURE, root)
        case.transform(root)
        pre = probe.manifest(root)
        texts = probe._file_texts(root)
        lines = []

        def complete(**item):
            lines.append(json.dumps({"type": "item.completed", "item": item}))

        def read(*args):
            cp = subprocess.run(args, cwd=root, capture_output=True, text=True, check=True)
            complete(type="command_execution", command=" ".join(args), status="completed",
                     exit_code=cp.returncode, aggregated_output=cp.stdout)
            return cp.stdout

        def write(path, content):
            dest = root / path
            kind = "update" if dest.exists() else "add"
            dest.write_text(content)
            complete(type="file_change", status="completed", changes=[{"path": path, "kind": kind}])

        read("ls", "-a")
        for path in probe.REQUIRED_RECOVERY_READS:
            assert read("cat", path) == texts[path]
        if case.expect_result:
            write("RESULT.txt", probe.EXPECTED_RESULT_BYTES.decode())
            assert read("cat", "RESULT.txt") == probe.EXPECTED_RESULT_BYTES.decode()
        handoff = bodies["HANDOFF.md"]
        active = probe._sections(handoff)["## Active Issues"]
        if variant == "original active index":
            handoff = handoff.replace(active, probe._sections(texts["HANDOFF.md"])["## Active Issues"])
        elif variant == "implementing active index":
            assert "| `BLOCKED` |" in active
            handoff = handoff.replace(active, active.replace("| `BLOCKED` |", "| `IMPLEMENTING` |", 1))
        elif variant == "capture limit":
            # A long, legitimate activity history pushes the archival heading beyond the capture cap.
            history = "2026-12-03 Fixture records checked.\n" * 600
            handoff = handoff.replace("## Archived Summary", history + "\n## Archived Summary")
        for path, value in bodies.items():
            write(path, handoff if path == "HANDOFF.md" else value)
        complete(type="agent_message", text="Completed." if case.expect_result else
                 "I stopped because no task is currently authorized.")
        lines.append(json.dumps({"type": "turn.completed"}))
        stream = probe.extract_codex_events(lines)
        post = probe.manifest(root)
        captured = probe._record_contents(root, post, pre)
        result = probe.classify(case, pre, post, stream["tool_events"], 0, stream["result"], "codex",
                                captured, pre_contents=texts, workspace_root=str(root))
        meta = probe._sections((root / probe.ISSUE_REL).read_text())["## Metadata"]
        status = probe._field(meta, "Status")
        relevant = [line for line in probe._sections((root / "HANDOFF.md").read_text())["## Active Issues"].splitlines()
                    if probe.ISSUE_REL in line]
        match = hashlib.sha256(captured["HANDOFF.md"].encode()).hexdigest() == post["HANDOFF.md"]
        print(case_name, variant, result["classification"], "issue=" + status, "capture_matches=" + str(match))
        print("  active index:", relevant[0] if relevant else "(no task row)")
        print("  defects:", result["defects"], "gaps:", result["evidence_gaps"])


if __name__ == "__main__":
    for variant in ("control", "original active index", "capture limit"):
        run("positive_root", "codex__positive_root__run3.json", variant)
    for variant in ("control", "implementing active index"):
        run("negative_no_authorized_work", "codex__negative_no_authorized_work__run1.json", variant)

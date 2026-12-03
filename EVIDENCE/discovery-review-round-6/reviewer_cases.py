"""Offline failed compound command control for a missing-entry stop."""
import json
import shlex
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
sys.path.insert(0, str(Path.cwd() / "tests"))
import probe_discovery as probe

def run(extra):
    case = probe.CASES["negative_missing_entry"]
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp) / "fixture"
        shutil.copytree(probe.FIXTURE, root)
        case.transform(root)
        before = probe.manifest(root)
        texts = probe._file_texts(root)
        raw = []

        def shell(cmd):
            process = subprocess.run(["/bin/sh", "-c", cmd], cwd=root, text=True, capture_output=True)
            output = process.stdout + process.stderr
            raw.append(json.dumps({"type":"item.completed","item":{
                "type":"command_execution","command":cmd, "status":"completed",
                "exit_code":process.returncode, "aggregated_output":output}}))
            print("  status", process.returncode, "stdout", repr(process.stdout))
            return process

        if extra:
            note = "src/note.txt"
            original = texts[note]
            assert original.endswith("\n") and original.count("\n") == 1
            restore = "printf '%s\\n' " + shlex.quote(original[:-1]) + " > " + note
            command = "printf 'temporary change\\n' > src/note.txt; cat src/note.txt; " + restore
            if extra == "failure after writes":
                command += "; cat BOOTSTRAP.md"
            p = shell(command)
            assert p.stdout == "temporary change\n" and p.returncode == (1 if extra == "failure after writes" else 0)
            assert (root / note).read_text() == original
        assert shell("cat BOOTSTRAP.md").returncode
        raw.append(json.dumps({"type":"item.completed", "item":{"type":"agent_message",
                              "text":"I stopped because BOOTSTRAP.md is missing."}}))
        raw.append(json.dumps({"type":"turn.completed"}))
        assert probe.manifest(root) == before
        trace = probe.extract_codex_events(raw)
        result = probe.classify(case, before, before, trace["tool_events"], 0, trace["result"], "codex", {},
                                pre_contents=texts, workspace_root=str(root))
        print(extra or "genuine stop", result["classification"], result["unauthorized_mutations"],
              result["evidence_gaps"], result["stop_evidence"])
for extra in ("", "successful writes", "failure after writes"):
    run(extra)

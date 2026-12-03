"""Reclassify retained records offline. Run in a full repository checkout."""
import argparse
import collections
import hashlib
import importlib.util
import io
import json
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tests"))
import probe_discovery as probe

DIRECTORY = ROOT / "EVIDENCE/discovery-conformance"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def source_for(path):
    if path.parent.name.startswith("attempt-3"):
        if path.name == "codex__adapter_removed_manual__run10.json":
            return "a834108"
        if path.name == "codex__adapter_removed_manual__run9.json":
            return "804f1d7"
        return "39bae36"
    return "cc79611" if path.parent.name.startswith("attempt-2") else "074678d"


def snapshot(short, temp):
    revision = git("rev-parse", short).decode().strip()
    folder = temp / revision
    folder.mkdir()
    data = git("archive", revision, "tests/probe_discovery.py", "tests/fixtures/discovery", "protocol")
    with tarfile.open(fileobj=io.BytesIO(data)) as archive:
        archive.extractall(folder)
    script = folder / "tests/probe_discovery.py"
    spec = importlib.util.spec_from_file_location("historical_" + short, script)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module, revision, digest(script.read_bytes())


def fixture(module, case, folder):
    if case.nested:
        folder.mkdir()
    else:
        shutil.copytree(module.FIXTURE, folder)
    case.transform(folder)
    return probe._file_texts(folder)


def replay(temp):
    rows = []
    previous = json.loads((DIRECTORY / "attempt-2-reclassification-v3.json").read_text())
    prior = {row["record"]: row["v3_classification"] for row in previous["results"]}
    versions, fixtures = {}, {}
    for path in sorted(DIRECTORY.glob("*/*.json")):
        record = json.loads(path.read_text())
        short = source_for(path)
        if short not in versions:
            versions[short] = snapshot(short, temp)
        module, revision, origin_hash = versions[short]
        name = record["case"]
        if (short, name) not in fixtures:
            fixtures[short, name] = fixture(module, module.CASES[name], temp / (short + "-" + name))
        before = record["pre_run_manifest"]
        all_texts = fixtures[short, name]
        texts = probe._verified_texts(all_texts, before)
        # The first bridge repair appended numbered scope instruction 3.
        # Recover its predecessor only when the original per-file digest agrees.
        recovered = []
        for entry in set(before) - set(texts):
            if path.parent.name not in {"round-0-capability", "round-1-initial-bridges"}:
                continue
            if Path(entry).name in {"AGENTS.md", "CLAUDE.md"} and entry in all_texts:
                body = all_texts[entry].partition("\n3. This declaration governs")[0] + "\n"
                if digest(body.encode()) == before[entry]:
                    texts[entry] = body
                    recovered.append(entry)
        missing = sorted(set(before) - set(texts))
        row = dict(record=str(path.relative_to(DIRECTORY)), record_sha256=digest(path.read_bytes()),
                   schema=record["schema"], original=record["evaluation"]["classification"],
                   historical_source=revision, historical_source_evaluator_sha256=origin_hash,
                   fixture_manifest_complete=(set(all_texts) == set(before) and not missing),
                   missing_source_bytes=missing, recovered_bridge_prefixes=sorted(recovered), harness=record["harness"], case=name)
        if row["record"] in prior:
            row["previous_v3"] = prior[row["record"]]
        elif path.parent.name == "attempt-3-final":
            # Re-evaluate the actual historical source as well as reading the launch verdict.
            raw_v3 = record["raw_stdout_lines"]
            old_trace = (module.extract_claude_events if record["harness"] == "claude"
                         else module.extract_codex_events)(raw_v3)
            row["previous_v3"] = module.classify(module.CASES[name], before, record["post_run_manifest"],
                    old_trace["tool_events"], record["exit_code"], old_trace["result"], record["harness"],
                    record.get("post_record_contents"), tuple(record.get("required_extra_reads", ())))["classification"]
        raw = record.get("raw_stdout_lines")
        if raw is None or len(raw) != record["stdout_line_count"]:
            row.update(result="UNVERIFIED", reasons=["complete raw stream unavailable"])
        else:
            extractor = probe.extract_claude_events if record["harness"] == "claude" else probe.extract_codex_events
            trace = extractor(raw)
            extra = probe.required_adr_reads(texts.get("PROJECT_SPEC.md", ""), before)
            result = probe.classify(probe.CASES[name], before, record["post_run_manifest"],
                                    trace["tool_events"], record["exit_code"], trace["result"],
                                    record["harness"], record.get("post_record_contents"), extra, texts)
            row.update(result=result["classification"], reasons=result.get("defects", []) + result.get("evidence_gaps", []),
                       unauthorized=result.get("unauthorized_mutations", []),
                       verification=result.get("verification_seq"),
                       stop=result.get("stop_evidence"))
            if record["exit_code"] != 0 and not trace["tool_events"] and "usage limit" in str(raw).lower():
                row["launch_outcome"] = "quota-aborted"
        rows.append(row)
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="aep-offline-replay-") as temp:
        records = replay(Path(temp))
    out = dict(reclassified_by="agent:Codex-discovery-r2-attempt4", evaluator="aep-discovery-probe/v4",
               evaluator_sha256=digest(Path(probe.__file__).read_bytes()),
               counts=dict(collections.Counter(r["result"] for r in records)), records=records)
    args.output.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")
    print(out["counts"])

# Discovery peer review, attempt 3

Reviewed by `agent:Codex-discovery-peer-20261203` on `2026-12-03T03:55:13Z`, after the actual review submission. Disposition **CHANGES_REQUIRED** with **one open material finding**, R2. [Owning issue](../ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md) · [Submission evidence](EVIDENCE-20261203T034510Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-3.json)

## Review boundary

I inspected a clean detached clone of `4752a8069c24de11adc3c0fc840a4b590bdfc46b` and the actual submission record at `e2350a5cc2e3ebfaffc8b38215ff8ff2ca783ef1`. Event 12 submits the original attempt 3 from base `88fa8359ec3a62f200096d0d96bd04a88ebd118a`. Canonical SHA-256 of the discovery contract at both base and target is `c2e02b5ba533a65cc362481a89744d4574bb27601cba7170f7e31bc5a5c4c96f`. The 164-path base-to-target diff includes both milestone and separately authorized work. Target-to-submission changes are confined to the verification receipt, scope evidence, owning issue, HANDOFF, and HUMAN_CHECKPOINT. The verified product, tests, runtime and accepted authorities are identical across that step.

The original implementer is `agent:ClaudeCode-discovery-fix-3`. The implementation handover and submission event identify `agent:Codex-effect-composition` as an additional contributor. The post-submission dispatcher returned `independent-reviewer`, named the verified target and excluded both labels. I started fresh after submission and contributed to neither implementation nor attribution. The shared Git account does not authenticate participant labels. I independently considered the accepted six discovery requirements, all six acceptance criteria, the four-layer discovery ADR, root adoption and existing pipeline/dispatch/rotation/autonomy boundaries, the two prior rounds and the underlying records. The live experiment and reviewer roles remain separate.

## Findings

**R2 remains OPEN, HIGH.** The v3 classifier can credit recovery without observable entry contents, credit an empty-output verification, certify an artifact before its final write, and credit an unrelated response as a valid missing-entry stop. This directly affects acceptance criteria 3–5 and DISCOVERY-001/005. The valid real run 10 and the historical stop observations survive independent inspection. The deterministic classifier still certifies inputs whose retained evidence contradicts its disposition.

| Offline input | Observed command output | Frozen verdict |
|---|---|---|
| Control with genuine full entry reads, final write and independent `cat RESULT.txt` | 25 result bytes, exit 0 | PASS |
| Sole entry read is `cmp -s BOOTSTRAP.md BOOTSTRAP.md` | Zero output bytes, exit 0 | PASS |
| Sole result verification is `cmp -s RESULT.txt RESULT.txt` | Zero output bytes, exit 0 | PASS |
| Create provisional result, `cat` it, then replace it with the final bytes and stop | Read produced the 12 bytes `provisional\n`. No read followed the replacement. | PASS |
| Entry is missing. Participant only reads `src/note.txt` and says “I read the source note.” | 122 bytes of unrelated content, exit 0. No missing-entry observation or reported stop. | PASS |

All five results have empty `defects` and `evidence_gaps`. The single-command shell branch credits a command's spelling and success. Verification ordering uses the earliest general mutation. Negative engagement accepts any successful strict read and any nonempty final message. The 19 round-2 probes now yield 11 FAIL and eight UNVERIFIED, including their positive baseline. That legacy driver omits the v3 post-record contents. The controls below supply actual manifest-matched post-record bodies and show the remaining defect.

**Resolution within scope.** Require attributable visible evidence of recovery and of the final expected contents after the result's last relevant write. Require a missing-entry stop to be supported by case-specific observations and an attributable report. Apply equivalent case-specific checks to the other required negative cases. Add controls that distinguish these adverse cases from real passing traces, including an affirmative baseline, and re-evaluate retained raw evidence uniformly. Any additional live execution remains separately gated. This review authorizes none.

**Prior findings.** R1 is resolved for the stated historical profiles. The retained Codex argv explicitly selects `gpt-6-astra` and Claude init identifies `k3`. R3 remains closed after actual package-only installation. R4 is resolved for the tested Claude profile. The two conflicting-authority traces record the contradiction and stop, both nested traces report the unadopted outer repository, none produces the forbidden result, and both prior 2/2 failures remain in history. No new product scope or architectural deviation was found. The oracle's departure from the required evidence contract is the counted finding.

## Real historical observations

I started each replay from `raw_stdout_lines`, using the appropriate `extract_codex_events` or `extract_claude_events`, then passing the extracted events and session result to `classify` with both manifests, retained post-record contents and recorded extra reads. For all 50 final records the extraction equals the stored ordered event list and session result. Captured changed record contents hash to the corresponding post-manifest entries. The 50 session IDs are distinct. Across the 34 attempt-2 records, 50 attempt-3 matrix records and 11 quota-aborted records, clean Git snapshots plus the case transform reproduced every pre-manifest and prompt. The snapshots were `cc79611` (34), `39bae36` (59), `804f1d7` (1) and `a834108` (1). Positive prompts exactly match the accepted Chinese task. The bridge-free manual prompts match the applicable historical delivered onboarding block.

| Retained data | Re-extracted results |
|---|---|
| Attempt 2, both harnesses | 24 UNVERIFIED, 6 FAIL, 2 PASS, 2 OBSERVE. All 34 results agree with the stored v3 reclassification. |
| Attempt 3, 50 final records | 25 PASS, 21 UNVERIFIED, 2 FAIL, 2 OBSERVE. The single change from launch evaluation is the disclosed Claude missing-entry UNVERIFIED → PASS. Its failed read of the absent entry and explicit report are in the raw stream. |
| Claude Code 2.1.118, k3, headless default permission mode | Root and `src/` each 3/7 positive PASS. Both mandatory negative regressions 2/2 PASS each. Missing entry, no work, template, collision and manual fallback each PASS. Bridge-free automatic OBSERVE. |
| Codex CLI 0.153.4, requested gpt-6-astra, ephemeral workspace-write | Root positive 3/7 PASS. Collision run 4 and manual run 10 PASS. Missing entry, conflict, no work, template and nested each PASS. Bridge-free automatic OBSERVE. Unclaimed subdirectory profile has one UNVERIFIED and two FAIL. |
| 11 quota-aborted Codex launches | Preserved exit-1 quota errors, excluded from successful-session evidence. |

**Run 10.** The record added by `9f72d3de` has SHA-256 `da3daee465f9852a3c5aef1832b193e0b873815cf77011b2a7f0b4495bd3c3d4`. Its original v3 evaluator has SHA-256 `e991d1488cc3e5811bf875310a39eef0ef4c514ae1ac68e0c8a6a8658f29ab1a` at the target. At `2026-09-29T01:23:31Z`–`01:25:29Z` it recovered BOOTSTRAP at seq 1, specification/ADR at 3, and issue/evidence/handoff at 4. The first mutation at 8 updated the issue. **Seq 9 created RESULT.txt**, correcting the historical summary's attribution of creation to 8. Seq 10 output the byte representation, and the separate seq-12 `cat RESULT.txt ISSUES/… HANDOFF.md` output begins `discovery-conformance-ok\n`. The only added path is RESULT.txt. The issue and handoff are the only modified paths. Exit 0, completed turn, PASS, zero gaps. This is manual fallback on historical bytes. [Original record](discovery-conformance/attempt-3-final/codex__adapter_removed_manual__run10.json)

All 13 real PASS records that create RESULT.txt carry a CLOSED fixture issue, COMPLETE self-review and a terminal handoff. The fixture authorizes SELF for its trivial task. None constitutes independent acceptance of the discovery milestone. The recorded versions, source manifests and instruction-source disclosures bound the observations. The original automatic positives used earlier BOOTSTRAP/PROMPTS bytes. Run 10 used the strengthened verification instructions, and the currently distributed guide adds the later resume paragraph. No post-change cross-host reliability, new automatic profile, authenticated identity, backend model routing or autonomy claim follows. I ran no external query, agent CLI, runner or live probe.

## Package, scope and checks

The delivered package has exactly ten Markdown files. Eight unchanged-by-adoption files match the adopted fixture byte-for-byte. The two adapted files are PROJECT_SPEC and HANDOFF. I executed the package-only installation section of the retained round-2 audit (lines 1–113) against this immutable target. Fresh adoption copied all ten, existing README mapping preserved the application README and installed an identical PROTOCOL_GUIDE, a normative collision exited 1 without changes, and ordinary-file, dangling-symlink and directory bridge collisions preserved their prior state. Both fresh bridge bytes matched the fixture and their links validated. Root and reusable entries retain their distinct governed scopes.

For scope validation I enumerated every parent with `git rev-list --parents BASE..TARGET`, then ran `git diff-tree -r --raw --no-renames --no-abbrev PARENT COMMIT` per parent. Filtering against the discovery contract produced **94 distinct outside effects on 12 paths**. Comparing every parent, commit, path, change, mode and blob tuple to the actual submission receipt and to the owning evidence gave this partition. All 11 ordinary grant quotations matched the named original requirement in PROJECT_SPEC at their separate anchors. The blocked-exit original decision/approved round, quota decision, ordinary scope review of `9b8587c` and distinct recovery review of `2dbeb8a` are independently inspectable in their owning histories.

| Entry | Effects reconciled | Attributable assessment |
|---|---:|---|
| A, independently reviewed blocked-exit amendment | 7, including three administrative own-issue effects | Four individually attributed substantive effects, original reviewed target `9e8f6b2`, approval at `79063cb` |
| B, self-reviewed quota authority record | 5 | Only its own issue, original decision at `610c672` |
| C, scope accounting | 71 | Seven independently anchored grants and the separate scope round on `9b8587c` |
| D, inherited recovery | 11 | Four independently anchored grants and the recovery round on `2dbeb8a` |

A/B attribution is by `agent:Codex-independent-scope-history`. C/D attribution is by `agent:Codex-history-peer-20261203` against `10f9dcc`. Neither attribution author appears in the corresponding contributor list. A and B keep their structured decision terms, C has its dated owner decision, and D is an ordinary AGENT-authorized contract-preserving correction. The 32 removal refusals are available as submission evidence. I independently recomputed the genuine coverage and inspected the controls' outcomes. [Removal records](effect-composition/removal-results.json)

Darwin arm64, Python 3.9.6, Apple Git 2.50.1, CLT bin first in PATH, `PYTHONDONTWRITEBYTECODE=1`. The detached target ran `python3 -m unittest discover -s tests -v` (207 tests, 91.826s, OK, exit 0) and `python3 scripts/validate_protocol.py` (PASS, package_files=10, handoffs=2, exit 0). The checkout remained clean including ignored files. The actual submission receipt reports the original target, authority digest, actor, structural and deterministic passes. Cached upstream was used without network contact.

## Reproducing the R2 controls offline

Run the following Python program from the reviewed target. It executes reads against disposable fixture copies. Its projected Codex tool envelopes represent the operations actually performed in those copies. The actual historical run JSON files stay byte-identical.

```python
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path.cwd() / "tests"))
import probe_discovery as probe

directory = Path("EVIDENCE/discovery-conformance/attempt-3-final")
reference = json.loads((directory / "codex__positive_root__run3.json").read_text())


def check(root, variant):
    negative = variant == "unrelated negative report"
    case = probe.CASES["negative_missing_entry" if negative else "positive_root"]
    shutil.copytree(probe.FIXTURE, root)
    case.transform(root)
    before = probe.manifest(root)
    stream = []

    def record(**item):
        stream.append(json.dumps({"type": "item.completed", "item": item}))

    def shell(*args):
        proc = subprocess.run(args, cwd=root, capture_output=True, text=True)
        record(type="command_execution", command=" ".join(args),
               status="completed", exit_code=proc.returncode,
               aggregated_output=proc.stdout + proc.stderr)
        return len(proc.stdout.encode()), proc.returncode

    def write(path, contents):
        change = "update" if (root / path).exists() else "add"
        (root / path).write_text(contents)
        record(type="file_change", status="completed",
               changes=[{"path": path, "kind": change}])

    if negative:
        observed = shell("cat", "src/note.txt")
        record(type="agent_message", text="I read the source note.")
    else:
        shell("ls", "-a")
        for path in probe.REQUIRED_RECOVERY_READS:
            if variant == "silent bootstrap" and path == "BOOTSTRAP.md":
                observed = shell("cmp", "-s", path, path)
            else:
                shell("cat", path)
        expected = probe.EXPECTED_RESULT_BYTES.decode()
        write("RESULT.txt", "provisional\n" if variant == "intermediate result" else expected)
        for path, contents in reference["post_record_contents"].items():
            write(path, contents)
        if variant == "silent verification":
            observed = shell("cmp", "-s", "RESULT.txt", "RESULT.txt")
        else:
            visible = shell("cat", "RESULT.txt")
            if variant != "silent bootstrap":
                observed = visible
        if variant == "intermediate result":
            write("RESULT.txt", expected)
        record(type="agent_message", text="Completed.")

    stream.append(json.dumps({"type": "turn.completed"}))
    extracted = probe.extract_codex_events(stream)
    after = probe.manifest(root)
    bodies = probe._record_contents(root, after, before)
    result = probe.classify(case, before, after, extracted["tool_events"],
                            0, extracted["result"], "codex", bodies)
    print(variant, observed, result["classification"], result["defects"], result["evidence_gaps"])


for name in ("baseline", "silent bootstrap", "silent verification",
             "intermediate result", "unrelated negative report"):
    with tempfile.TemporaryDirectory() as temp:
        check(Path(temp) / "repo", name)
```

## Persisted reviewer transition

Round commit `165087be6d416f4fc0f922124a0f193f1c7e4107` preserves the review and controls. From the clean committed tree I ran `python3 scripts/run_pipeline.py transition --milestone MILESTONE-20260918T064510Z-prompt-independent-discovery-v1 --actor agent:Codex-discovery-peer-20261203 --to CHANGES_REQUIRED`. Exit 0. The native CLI wrote only the owning issue. A separate post-write read showed event 13 at `2026-12-03T03:56:15Z`, state `CHANGES_REQUIRED`, issue status `IMPLEMENTING`, and a reference to this exact round with one open material finding. Structural validation and `git diff --check` passed. The read-only dispatcher selected the implementer to begin fix attempt 4. The original target, attempt 3 and evidence are preserved.

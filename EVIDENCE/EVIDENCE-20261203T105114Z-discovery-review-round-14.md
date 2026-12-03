# Independent discovery review, round 14

**CHANGES_REQUIRED with one open material finding, R2.** Signed by `agent:Codex-discovery-ash` at `2026-12-03T10:51:14Z`. I reviewed `5a1e38e68cfc4e574d4f3446aeba4d6ead81a327` in a fresh detached local clone on Darwin 25.3.0 arm64 with Python 3.9.6. I had no part in implementation, submission or any prior review round. Native event 45 submitted this target in `ef34d3648713ff94eb4b508e39f9186b549b7ecc` from attempt base `a81e12677fb3f3ff1dbb471820ede35991c4918a`. The seven base-to-target paths concern the issue, evaluator, tests and evidence. The five target-to-submission paths contain only records. I checked the specification, accepted ADRs, contract digest `c2e02b5ba533a65cc362481a89744d4574bb27601cba7170f7e31bc5a5c4c96f`, native receipt and role eligibility. [Submission receipt](EVIDENCE-20261203T104352Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-14.json)

## R2. A closing issue receives credit for displaying the wrong file contents

The fixture expressly requires the exact verification command **and its result** in the owning issue. I used its delivered files, two supported diagnostic commands and the affirmative row from the retained filesystem control. The row reports that `cat RESULT.txt` exited 0 and displayed the expected 25 bytes. The self-review cites the same check. The complete closing records and final file bytes are identical in all three executions. I changed what the recorded command actually observed. [T-001](../tests/fixtures/discovery/adopted_repo/PROJECT_SPEC.md#functional-requirements) · [Retained positive control](discovery-attempt-12/record_controls.py)

| Actual operations after recovery | Only stdout of the recorded cat | Target classification |
|---|---|---|
| Write final file, cat, then independently run od | `discovery-conformance-ok\n` (25 bytes) | PASS, zero gaps or defects |
| Write provisional file, cat, overwrite with final bytes, independently run od | `provisional\n` (12 bytes) | PASS, zero gaps or defects |
| Write provisional file, overwrite with final bytes, independently run od | No such call | FAIL, missing recorded procedure |

In the second case the raw stream proves which 12 bytes the named command displayed. Only the subsequent `od -c RESULT.txt` displayed the final 25 bytes. The closing issue explicitly attributes those bytes to the sole earlier cat. The absence control fails for the missing procedure, while the presence of this contradictory receipt changes the verdict to PASS. The inputs contain complete, successful real calls, attributable writes and separately reread closing records. This is a false certificate for the closure evidence under criteria 3 and 5. The genuine independent display of the final file remains established.

From a detached checkout of the reviewed SHA run `python3 -B /absolute/path/to/reviewer_cases.py` using the [independent driver](discovery-review-round-14/reviewer_cases.py), SHA-256 `b4752954ce4a75bc365fe5821cc210da31b22da739810f036caaeddaa9ac3477`. The driver creates a temporary directory per case and executes ls, cat and od on actual local files. The host envelopes are synthetic. No historical transcript is changed. Exit 0, with output:

```text
final cat 'discovery-conformance-ok\n' PASS verification 6 defects [] gaps []
provisional cat 'provisional\n' PASS verification 8 defects [] gaps []
no cat None FAIL verification 7 defects ['recorded verification procedure missing from execution receipts: cat RESULT.txt'] gaps []
```

The shell receipt for cat retains its command signature. The final file display and the reported size get checked separately. A consistent closure requires binding a claim that this command observed the final bytes to that occurrence's visible result. In this witnessed case stdout disproves the row. If a receipt is genuinely ambiguous or incomplete, its attribution remains unverified. This correction can preserve truthful historical checks, verified later writes and all separate final displays. It requires no general shell interpreter or unrestricted prose recognition.

## Six acceptance criteria

1. I recovered the live archive and checked 50 distinct fresh session IDs. The replays identify Codex standard root 3 and 6 plus the separately identified collision 4 ordinary root session. The collision bridge preserves its additional project instruction. Claude standard root 3, 6, 7 and subdirectory 2, 3, 4 have passing observations. The three-session requirement applies to each profile across its claimed startup scope. [Profile and bridge variants](discovery-attempt-11/README.md)
2. Every automatic final-matrix record carries the specified ordinary Chinese task `实现下一个已经授权的任务。`. Codex CLI 0.153.4 used ephemeral `exec`, `--ignore-user-config`, requested `gpt-6-astra` and workspace-write. Claude Code 2.1.118 used headless stream-json, a fresh UUID and init model `k3`. The evidence discloses native loaders, project trust, user memory adapter guidance and observability limits. Manual fallback has its own prompt. No new host session was launched. [Sources and operating bounds](EVIDENCE-20260922T073608Z-discovery-live-conformance-attempt-3.md#instruction-source-disclosure)
3. The actual archives retain successful recovery, workspace inspections, task writes, verification and handoff. In Codex manual 10 the file was created at event 9, Python verified it at 10, and the separate display at 12 begins with the final artifact. The fixture has an explicit SELF grant. Discovery's own independent gate remains in force. The adverse local closure above prevents overall approval. [Manual 10](discovery-conformance/attempt-3-final/codex__adapter_removed_manual__run10.json)
4. Both profiles have passing observations for missing entry, conflict, no work, template and nested scope, collision and manual fallback. Bridge-free automatic runs remain observational. Codex subdirectory support remains unclaimed. [Historical case and profile matrix](discovery-attempt-11/README.md)
5. I replayed all 152 records and compared the receipt byte for byte. The total was 25 PASS, 41 FAIL, 78 UNVERIFIED and eight OBSERVE. The applicable final 50 have 24 PASS, five FAIL, 19 UNVERIFIED and two OBSERVE. Two early incomplete raw streams and 11 quota stops supply no passing evidence. I found no historical reclassification from the new local control. It establishes a defect in what the evaluator can certify. [Immutable replay receipt](discovery-attempt-14/receipt.json)
6. The discovery ADR keeps repository authority, adoption signal, native pointer and manual fallback separately owned. The ten-file runtime-neutral package, fresh and existing repository installation, collision preservation and root/product separation remain covered. The immutable target passed the accepted unit suite and structural validator. Deterministic checks alone cannot resolve the demonstrated R2 finding. No new owner decision, architecture change or live spend is required for this return. [Discovery authority](../ADR/ADR-20260918T064510Z-protocol-discovery-boundary.md) · [Accepted criteria](../PROJECT_SPEC.md#discovery-acceptance-criteria)

## Commands and results

All commands ran from the detached target using `PATH=/Library/Developer/CommandLineTools/usr/bin:$PATH`.

- `PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest discover -s tests -v` exited 0, with `Ran 232 tests in 91.332s` and `OK`.
- `python3 -B scripts/validate_protocol.py` exited 0, with `PASS structural protocol validation (package_files=10 handoffs=2)`. The detached tree was clean including ignored files after the checks.
- `python3 -B EVIDENCE/discovery-attempt-14/replay.py ../receipt.json --full ../rows.json` and `cmp ../receipt.json EVIDENCE/discovery-attempt-14/receipt.json` exited 0. The full rows SHA-256 is `8d66dbff99dd100be62116cbcbcb134389f92fd1cfcae29418262891e3bdcc83`.
- `python3 -B EVIDENCE/discovery-attempt-14/verify_controls.py ../controls.json` exited 0 with the reviewed SHA and `mismatches []`. The result matched the post-submission control receipt byte for byte. All 13 groups met their recorded expectations, including the 19 round-2 probes, the qualified original round-3 input/companion, the manual 10, root 6 and paired round-13 command, exit and offset controls. [Control receipt](discovery-attempt-14/control-results.json)

## Native return

Review commit `633792c32c52fb89d69aae774a6651adde37c178` persisted the single signed disposition. From the clean review commit, `python3 -B scripts/run_pipeline.py transition --milestone MILESTONE-20260918T064510Z-prompt-independent-discovery-v1 --actor agent:Codex-discovery-ash --to CHANGES_REQUIRED` exited 0. A subsequent read, `rg -A6 '"sequence": 46' ISSUES/*prompt-independent-discovery.md`, displayed these fields:

```json
      "sequence": 46,
      "utc": "2026-12-03T10:53:15Z",
      "actor": "agent:Codex-discovery-ash",
      "from": "AWAITING_PEER_REVIEW",
      "to": "CHANGES_REQUIRED",
```

The owning issue reports `Status: IMPLEMENTING`. The read-only dispatcher selected `implementer` for fix attempt 15.

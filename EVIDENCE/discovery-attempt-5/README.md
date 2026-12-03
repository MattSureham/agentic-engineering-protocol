# Discovery R2 follow-up after the fourth peer review

The fourth reviewer returned attempt 4 at 21b94f22315a24bf219d25c6ce61414643dd386b through the native gate. The implementer started attempt 5 through the dispatcher-selected retry at base 8359017191757f50f1b170575766b5eda89c0896. Participant agent:Codex-discovery-r2-attempt4 contributed to both attempts and is ineligible to review or accept either. The discovery contract and earlier events are preserved. [Fourth independent review and literal examples](../EVIDENCE-20261203T065939Z-discovery-review-round-4.md)

## What changed

Literal workspace paths and shell expansion are distinct. A redirect whose destination cannot be resolved creates a verification barrier. Native edit targets and bounded shell/Python effects are checked against the fixture. A true stop requires both an attributable decision about the current fixture and known effects throughout the trace. Directly observed unauthorized changes fail even if reverted. Opaque operations leave a gap. A malformed or unfinished raw stream cannot establish a complete chronology.

Completion also requires an identifiable closed owning issue, observed verification, a recorded SELF outcome and a terminal handoff. The historical free-text record and the independently observed tool output serve different purposes. Text matching supports a bounded family of report forms. Ambiguous forms may remain unverified. The peer inspects the substance of the applicable real records.

## Independent inputs exercised offline

| Input from the archived rounds | v5 outcome |
|---|---|
| Complete round-3 positive | PASS |
| Silent BOOTSTRAP / silent RESULT / provisional RESULT / unrelated reply | FAIL / UNVERIFIED / UNVERIFIED / UNVERIFIED |
| Round-4 complete positive / partial entry / silent result | PASS at 8 / FAIL / UNVERIFIED |
| Wildcard writes after verification | UNVERIFIED |
| Same writes followed by final display | PASS at event 11 |
| Empty handoff and wrong open issue | FAIL |
| Temporary unauthorized copy followed by deletion | FAIL, RESULT.txt attributed |
| Stop on a different task | UNVERIFIED |
| Five genuine case-specific stops | Five PASS |
| Same five observations with a fenced example from a different task | Five UNVERIFIED |

Reproduce from the exact target by running the round-3 Python block unmodified and then running `python3 -B EVIDENCE/discovery-review-round-4/reviewer_cases.py`. Inspect both the verdict and verification event. The original round-2 driver also runs as `python3 -B EVIDENCE/discovery-review-round-2/reviewer_probes.py .`. Its 19 inputs include a synthetic baseline lacking valid completion records.

## Historical replay

Run `python3 -B EVIDENCE/discovery-attempt-5/replay.py /tmp/discovery-v5.json` and compare the entire output to [the v5 ledger](replay-results.json). For the original v4 replay, use checkout 21b94f22315a24bf219d25c6ce61414643dd386b. The shared extraction procedure checks the historical sources and pre-manifests. The new runner compares every raw file digest and records the launch, earlier v3 where available, v4 and v5 results. The two initial capability records still lack complete raw output.

The 152 individual classifications agree with v4. There are 27 PASS, 38 FAIL, 79 UNVERIFIED and 8 OBSERVE. Relative to launch, 42 PASS became UNVERIFIED, 27 PASS became FAIL, 14 FAIL became UNVERIFIED, three UNVERIFIED became PASS and one TIMEOUT became UNVERIFIED. The 50 applicable final records include 26 PASS, two FAIL on the unclaimed Codex subdirectory profile, 20 UNVERIFIED and two OBSERVE. The eleven aborted launches add no passing evidence.

The genuine completed-task witnesses are Claude root 3/5/6/7, subdirectory 2/3/4, manual 1 and collision 1; Codex root 3/6/7, collision 4 and manual 10. Run 10 verifies at 12 following creation at 9. All required actual stops remain covered, including two each for the previously failing Claude conflict and nested cases. No required historical case needs another session. Additional spend, session and runtime budgets are zero. [Detailed historical profile and fixture limits](../discovery-attempt-4/README.md)

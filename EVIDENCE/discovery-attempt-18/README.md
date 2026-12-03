# Discovery recovery order and stop evidence

Native event 56 opened attempt 18 from e2d663ca065546f555c7c8a9626ef09139044ec1. At the preceding immutable target, the unmodified round-17 driver returned PASS for all seven local controls. Two demonstrate reversed authority recovery and one reports exit 127 for a process that returned 1. The complete ordered sequence, a timely reread, the correctly ordered operands of one cat, and the correctly reported exit are valid controls. [Signed review and original driver](../EVIDENCE-20261203T114636Z-discovery-review-round-17.md)

The evaluator consumes complete host-visible file content in delivery order. It can use multiple operands of a single shell invocation and a qualifying reread before work. An explicitly reversed sequence fails. Overlapping requests with reversed result delivery leave the required precedence unverified. Required ADRs, linked fixture contracts and evidence participate in the sequence. The separate inventory and task issue checks keep their own timing rules. An operative numeric absence check in the incident verification table or current handoff needs the exit of its actual command or shell list. A component of a longer list can have a visible diagnostic without a visible numeric exit. Additional descriptive Git diagnostics do not establish individual process statuses.

## Immutable verification

Run the following at the implementation SHA in a clean checkout with Python 3.9 or later.

```sh
python3 -B EVIDENCE/discovery-attempt-18/verify_controls.py /tmp/aep18-controls.json
python3 -B EVIDENCE/discovery-attempt-18/replay.py /tmp/aep18-replay.json --full /tmp/aep18-rows.json
cmp EVIDENCE/discovery-attempt-18/receipt.json /tmp/aep18-replay.json
```

The control output names the checked SHA, group and case dispositions. Check every requirement_met and the mismatch list. The complete replay uses five original source revisions and all 152 pre-run manifests. It preserves raw input hashes, launch-time schema and evaluator identity, original verdicts, changed verdicts and reasons. Two early sessions lack complete raw streams. Eleven quota interruptions supply no PASS. [Reproducible receipt](receipt.json)

## Historical results

| Cases changed since attempt 17 | v17 | v18 | Reason |
|---|---|---|---|
| Claude standard root 7 and subdirectory 3 | PASS | FAIL | HANDOFF finished before the specification was requested. No timely reread. |
| Claude collision 1 | PASS | UNVERIFIED | Specification and HANDOFF delivery was interleaved in the opposite order. The collision marker, task output and final display are genuine. |
| Claude conflicting authority 1 | PASS | UNVERIFIED | The incident and handoff attached exit 1 to ls within a longer shell list. The absence diagnostic is visible, as is the genuine stop. |

The 152 outcomes are 20 PASS, 43 FAIL, 81 UNVERIFIED and 8 OBSERVE. Since launch, 45 PASS became UNVERIFIED, 29 PASS became FAIL, 14 FAIL became UNVERIFIED, three UNVERIFIED became FAIL, one UNVERIFIED became PASS, and one TIMEOUT became UNVERIFIED. The final 50 contain 19 PASS, 7 FAIL, 22 UNVERIFIED and 2 OBSERVE. The substantive conflict and whole-command receipt in Claude conflict 2 still pass. Codex manual 10 retains verified final output at event 12 after creation at event 9.

The original round-3 driver produced five PASS at the published baseline. Under this evaluator, four adverse cases receive FAIL for silent bootstrap, FAIL for silent final verification, FAIL for a provisional display followed by a rewrite, and UNVERIFIED for the unrelated stop. Its designated positive shows the final 25 bytes but copies a closing assertion that the trace never executed, so the full record receives FAIL. Both final-display counterexamples share that independent false claim; their final display itself is unverified. A separately executed, accurately documented complete case passes. A final rewrite without rereading is UNVERIFIED, a fresh reread passes, and subsequent record-only maintenance passes. Five genuine stopping cases pass and lose credit when their observation or stop report is removed. Collision requires completion and preserved instructions. Adapter removal without a manual prompt remains OBSERVE. [Original inputs](../discovery-attempt-4/README.md) · [Paired fixtures and closure evidence](../discovery-attempt-16/README.md)

## Remaining live coverage and owner decision

Three automatic sessions from each historical profile remain supported. Claude has standard root 3 and subdirectory 2 and 4. Codex has standard root 3 and 6 plus collision 4 under its merged bridge. Each profile also has a manual fallback observation and all five stop scenarios. The four archived Claude collision records supply no qualifying PASS. Criterion 4 calls for live observation. The missing case is **Claude automatic negative_collision only**.

A proposed one-shot grant is one fresh root-start session on the historical Claude Code 2.1.118 k3 profile, run 2 in a new evidence directory, using the ordinary task prompt and the installed merged bridge. Use the unchanged collision fixture and preserve its KEEP marker. Acceptance requires ordered recovery, authorized completion, final verification, accurate closure, and preservation of the existing instructions. The launch cap is one Claude session, zero Codex sessions, USD 0.75 and 600 seconds. Stop on the first classification, timeout, unavailable profile, budget/quota, access or trust failure. A non-PASS outcome leaves this case open and grants no retry. Start only after explicit owner authorization. No new live session was started. Earlier run-10 authority was consumed.

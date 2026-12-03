# Discovery R2 and failed compound commands

The sixth reviewer reproduced a transient edit that v6 classified as a valid stop solely because the last command exited nonzero. The native reviewer transition returned target 610edb2320f858ddec6e4cdba541f38525ec5ff3 to CHANGES_REQUIRED. Attempt 7 began from 14bcb3dfc2602e2e15068e4442f9bf29298eb7c0. The implementation, review and transition records for the preceding attempts remain separate. [Sixth review and executable controls](../EVIDENCE-20261203T073434Z-discovery-review-round-6.md)

The same trace-scope check now governs successful tasks, stops and nested scope. It distinguishes witnessed unauthorized writes, possible effects whose execution is uncertain, and ordinary failed read-only probes. Write provenance is also required for changed coordination records. A command's final exit code cannot erase earlier visible output or establish the success of every earlier statement. The specific intermediate-write witness recognizes an initial literal overwrite followed by an attributable display different from the original bytes. Other unsupported compound forms can yield UNVERIFIED. The evaluator does not execute recorded shell/Python programs or certify the meaning of unrestricted prose.

| Sixth-round trace | Submitted v6 | Repaired evaluator |
|---|---|---|
| Genuine failed BOOTSTRAP read and matching stop report | PASS | PASS |
| Modify src/note.txt, display changed bytes, restore original, exit 0 | FAIL | FAIL, src/note.txt |
| Same modification, display and restoration followed by a failing entry read, exit 1 | PASS | FAIL, src/note.txt |
| Possible protected write without evidence that it executed, failed/unknown outer status (unit controls) | — | UNVERIFIED |
| Visible protected write with unknown outer status (unit control) | — | FAIL |

The third-round control and four adverse inputs retain PASS / FAIL / UNVERIFIED / UNVERIFIED / UNVERIFIED respectively. The 18 fourth-round, 10 fifth-round and three sixth-round inputs run from their original scripts. Wildcard rewrites require a fresh display at 11, scope remains enforced for both success and stop cases, contradictory handoffs abstain and genuine stops pass. The 19 earlier synthetic-record probes remain non-passing. No live probes ran.

To regenerate the complete per-record evidence from the implementation checkout, run `python3 -B EVIDENCE/discovery-attempt-7/replay.py /tmp/v7-receipt.json --full /tmp/v7-ledger.json`. Compare the receipt byte for byte with [receipt.json](receipt.json). It binds the full ledger digest, the original v6 ledger, the v7 evaluator and the per-record field differences. Original record hashes, historical source revisions and launch evaluations are retained. The two initial capability streams are incomplete. The other 150 raw streams were freshly extracted.

All 152 classifications agree with v6: 27 PASS, 38 FAIL, 79 UNVERIFIED and eight OBSERVE. The 50 applicable final cases yield 26 PASS, two FAIL on the unclaimed Codex subdirectory mode, 20 UNVERIFIED and two OBSERVE. The eleven quota-aborted attempts contribute no success. The [profile table and launch comparisons](../discovery-attempt-4/README.md) identify the 14 completed tasks and 12 stops, including genuine run 10, created at event 9 and verified at event 12. No evidence gap in a mandatory historical case requires a new session, resource allocation or change of supported profile. The independent review adjudicates this target.

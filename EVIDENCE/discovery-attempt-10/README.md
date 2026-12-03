# Discovery R2 intermediate record evidence

Event 32 opened attempt 10 from `6be59da118431a835437e6f4d75585753dd5d43c`. The ninth independent review identified an intermediate issue transition that violated a stop and the different evidentiary meanings of a missing read and an incomplete trace. [Signed ninth round and portable driver](../EVIDENCE-20261203T084621Z-discovery-review-round-9.md)

| Original ninth-round input | v10 |
|---|---|
| Complete recovery, creation and display | PASS |
| Clipped BOOTSTRAP event | UNVERIFIED |
| Complete trace omits the BOOTSTRAP read | FAIL |
| Clipped event plus wrong final result bytes | FAIL |
| Display before the last result write | UNVERIFIED |
| Correct no-work stop and blocked issue | PASS |
| Undisplayed intermediate issue, actually BLOCKED | UNVERIFIED |
| Undisplayed intermediate issue, actually IMPLEMENTING | UNVERIFIED |
| Fully displayed intermediate BLOCKED issue | PASS |
| Fully displayed intermediate IMPLEMENTING issue, ultimately BLOCKED | FAIL |

The two undisplayed executions produce identical retained inputs, including their post-manifests and closing records. A later screenshot or file digest cannot reconstruct an overwritten version. The shared version analysis accepts an independent full-file display associated with that specific write, or a matching native Edit/Write operation and successful receipt replayed against its actual preceding image. The endpoint may establish the last version of a record. Missing intermediate images, incompatible witnesses, ambiguous overlaps and multiple writes within one shell operation leave an evidence gap. Native before/after bytes can independently order overlapping tool envelopes. A failed or incomplete session can still demonstrate a wrong artifact or an observed forbidden effect.

The original third-round control and all later reviewer drivers remain available. The complete recovery positive, five genuine stops, collision completion, stopped handoff, witnessed investigation note, late RESULT re-verification and permitted record-only change retain their meaning. Automatic startup with the adapter removed remains observational.

Run `python3 -B EVIDENCE/discovery-attempt-10/replay.py /tmp/v10.json --full /tmp/v10-rows.json` from the target checkout. Compare the receipt byte for byte with [receipt.json](receipt.json). All previous ledger hashes and original record digests are checked. Six historical records acquired different diagnostic details relative to v9, with zero disposition changes. Of 152 sessions, 27 pass, 38 fail, 79 remain unverified and eight remain observational. The 50 applicable final sessions include 14 passing completions and 12 passing stops. Four Claude stops made successive edits to the owning T-001 issue. Their successful native Edit receipts independently reproduce the intermediate blocked versions, including the two overlapping pairs in the template case. Run 10 remains a genuine Codex manual recovery with its final contents displayed at event 12 after creation at event 9. Historical coverage requires zero new sessions, spend or execution time. [Original launches, classification changes and declared profile boundaries](../discovery-attempt-4/README.md)

The first pre-submission comparison at b1c1651 exposed nondeterministic ordering of simultaneous per-file diagnostics. The implementer interrupted that verification before a transition or receipt was written. The native state remained IN_PROGRESS. Sorting record paths gives byte-identical replay receipts in separate processes with PYTHONHASHSEED 17 and 431. The disposition of every session is unchanged.

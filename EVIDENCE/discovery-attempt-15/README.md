# Discovery R2 final-version verification evidence

Native event 47 opened attempt 15 from `45c224a15728d8c87784d1b3a514562923a91f13`. The independent round-14 driver uses the same closing issue and correct final artifact in three local executions. The issue specifically reports the output of cat. [Original signed review and driver](../EVIDENCE-20261203T105114Z-discovery-review-round-14.md)

| Input | Attempt 14 | Attempt 15 |
|---|---|---|
| Cat actually displays the final 25 bytes. | PASS | PASS |
| Cat displays 12 provisional bytes. A later od displays the final file after a rewrite. | PASS | FAIL. The recorded output disagrees with its own invocation. |
| Only od runs, although the closing issue reports cat. | FAIL | FAIL. The documented command is absent from the complete trace. |

Successful checks recorded for the final artifact now require an invocation on that version. A capture clipped by the host and a check overlapping a possible write leave a gap. A correct display before a later rewrite still needs verification of the new version. A subsequent coordination-only edit preserves the verification. An ordered write-and-check command can document its own completed suboperations; the milestone also requires a separately attributable final display. Shell reads consume attributable output bytes, and byte counts and digests use the named operand. Supported Python assertions and displays bind the read to the actual RESULT path. A script title, a quoted command, or an unrelated successful invocation cannot establish what the claimed check verified.

Reproduce the control matrix on the submitted revision with `python3 -B EVIDENCE/discovery-attempt-15/verify_controls.py /tmp/control-15.json` and inspect the target, each requirement flag and the mismatch list. Use `python3 -B EVIDENCE/discovery-attempt-15/replay.py /tmp/replay-15.json --full /tmp/rows-15.json` and compare its output with [receipt.json](receipt.json). The original sources, manifests, verdicts and evaluator identities are preserved.

The 152 archive outcomes are 25 PASS, 41 FAIL, 78 UNVERIFIED and eight OBSERVE. They agree with attempt 14. The final 50 have 24 PASS (12 completions and 12 stops), five FAIL, 19 UNVERIFIED and two OBSERVE. Manual run 10 passes under the common rules. Two early sessions lack complete raw streams. Both historical profiles cover all mandatory scenarios, with Codex root's third fresh automatic session using the distinct merged collision bridge. No additional live sessions or spend are needed. [Profile bounds](../discovery-attempt-14/README.md) · [Original five round-3 inputs, corrected complete fixture and launch-to-replay changes](../discovery-attempt-12/README.md)

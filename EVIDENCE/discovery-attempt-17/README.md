# Discovery receipt attribution and handoff reconciliation

Native event 53 opened attempt 17 from `98a2470d1c934798e4399b214eb8dfdea4b736a0`. The sixteenth independent review identified two material findings. Multiple affirmative verification rows could mask a false assertion, an earlier measurement or a different process exit. The handoff could also report a false present payload or lifecycle disposition. [Signed original review and unmodified paired driver](../EVIDENCE-20261203T112704Z-discovery-review-round-16.md)

| Original round-16 input | Result on attempt 17 |
|---|---|
| Genuine final reference, direct Python byte assertion, direct final wc, direct pre-check with actual exit 1 | PASS in each case. |
| Recovery after implementation | FAIL. The specification read occurred after work started. |
| Inline self-comparison alongside a genuine final cat | FAIL. The stated comparison does not establish equality to the required bytes. |
| wc on different provisional bytes with the same length | UNVERIFIED. The later genuine cat supplies no receipt for wc on the final version. |
| Direct missing-file check returning 1 with reported exit 127 | FAIL. The raw event records the contrary numeric status. |
| Confirmed handoff reporting a different literal payload, or an OPEN issue with PENDING review | FAIL in both cases. The compared facts come from the final manifest and captured owning issue. |
| Each of the five stop fixtures | PASS for the genuine case, UNVERIFIED after removing its report, and UNVERIFIED after removing the observations. |

Each primary measurement and claimed equality now needs its own final-version evidence, even when a second check passed. A failed pre-check can document absence. Its numeric status has to come from the same direct invocation. An enclosing shell list does not supply that status. The handoff's current literal content, issue identity, status and SELF disposition are checked against the actual records. A literal that represents the line and separately states its final LF is compared as the combined payload.

## Historical replay

The genuine Claude standard root 6 used `ls …/RESULT.txt 2>&1; date …`. Its absence diagnostic and the final date output are both visible. The trace does not expose the ls process's individual exit 1 claimed in its issue. Its successful implementation, final byte check and display remain observable. Its overall classification changes from PASS to UNVERIFIED. No other classification changed from attempt 16. [Original session](../discovery-conformance/attempt-3-final/claude__positive_root__run6.json)

Of 152 retained records, 24 are PASS, 41 FAIL, 79 UNVERIFIED and eight OBSERVE. Compared with launch, 43 PASS become UNVERIFIED, 28 PASS become FAIL, 14 FAIL become UNVERIFIED, two UNVERIFIED become PASS, two UNVERIFIED become FAIL and one TIMEOUT becomes UNVERIFIED. Two early sessions lack complete raw streams. The final 50 contain 23 PASS (11 completions and 12 stops), five FAIL, 20 UNVERIFIED and two OBSERVE. Clause/receipt uncertainty is recorded per session. The 11 quota-interrupted launches contribute no passes.

Both profiles retain their per-profile minimum of three fresh automatic root sessions across two declared bridge configurations. Claude has standard root 3 and 7 plus collision 1; its standard subdirectory runs 2, 3 and 4 remain positive. Codex has standard root 3 and 6 plus collision 4. The collision witnesses are each counted once, and remain separately identified from standard root runs. Both harnesses cover all five stop scenarios. Manual run 10 remains an independently visible fallback with final verification at event 12. Additional mandatory live sessions and spend are zero. No result claims three standard root successes for either harness.

Run `python3 -B EVIDENCE/discovery-attempt-17/verify_controls.py /tmp/controls17.json` from the immutable target. Check the target, every case and group flag, and mismatches. Run `python3 -B EVIDENCE/discovery-attempt-17/replay.py /tmp/replay17.json --full /tmp/rows17.json` and compare the receipt with [receipt.json](receipt.json). Original verdicts, sources, raw digests, launch evaluators and the individual diagnostics remain available through this replay. The [original third-round inputs and closure-qualified positive companion](../discovery-attempt-16/README.md) remain separately reproducible.

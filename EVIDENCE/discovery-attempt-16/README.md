# Discovery verification and terminal SELF records

Native event 50 opened attempt 16 from `b6a825c8cad6047ae3918872e6916ee1219a8228`. Round 15 returned two material findings. The original reviewer preserved the actual Codex manual 10 and Claude subdirectory 2 sessions and added six paired inputs built with real local files. [Original independent review and executable controls](../EVIDENCE-20261203T110832Z-discovery-review-round-15.md)

| Original input | At the reviewed attempt 15 | At attempt 16 |
|---|---|---|
| Codex manual 10 and Claude subdirectory 2 | Both PASS | Both PASS; final displays at events 12 and 14. Each has five completed checklist items and a clear blocker. |
| Python equality against required bytes | PASS | PASS. The same script fails on a provisional artifact. |
| Python self-comparison claimed to verify REQ-001 | PASS | FAIL. The assertion compares the observed value only to itself. |
| Digest with its reported command actually executed | PASS | PASS. Both the invocation and the digest agree. |
| Same digest attributed to an absent command | PASS | FAIL. The complete trace has no such invocation. |
| CLOSED with pending review fields and an unchecked item | PASS | FAIL. The issue contradicts its terminal certification. |
| CLOSED with a current outstanding owner blocker | PASS | FAIL. The active VERIFYING blocker is incompatible with a terminal handoff. |

The verification table and standalone fenced proof now require a supported check on the final version. Secondary measurements that identify an executed command are bound to that command and its visible output. A completed issue must contain the required SELF fields, the operative checklist of the adopted issue, and an established current blocker disposition. A pending field or unchecked item is contrary evidence. Missing or unrecognizable evidence leaves a gap. Quoted, fenced and commented examples supply no operative fields. The original explicit clear state is compatible with preserving prior blocker history.

## Original and qualified controls

The original third-round driver still produces FAIL, FAIL, FAIL, FAIL and UNVERIFIED in its published order. Its designated positive displays the correct final 25 bytes but borrows a closing record claiming a Python check that it never ran. The two final-display counterexamples fail independently for that borrowed claim; their final file reads remain unverified. [Original five inputs and baseline reproduction](../discovery-attempt-4/README.md) · [Comparison to the genuine Codex root-3 trace](../discovery-attempt-12/README.md)

The original attempt-12 filesystem driver corrected the copied command but left the adopted closure checklist unchecked in all ten variants. They now all receive FAIL under the full closure gate. Their separate component outcomes are retained, including the verification sequence. The new [paired companion](record_controls.py) changes the final checklist in a separately executed copy of those fixtures. The same reads and writes are performed again. Full completion, record-only maintenance, a rewrite with fresh display, witnessed early note and collision pass. Rewriting without rereading or a path-only intermediate note remains unverified. A known unexecuted command fails. The untouched round-14 driver's correctly closed final-cat case also passes. All five genuine stops remain supported.

## Offline reproduction

From the immutable target run `python3 -B EVIDENCE/discovery-attempt-16/verify_controls.py /tmp/controls16.json`. Its report identifies the actual SHA and each expected condition. The historical attempt-12 exercises are invoked directly so that the old driver's assertion of its then-expected verdict cannot prevent examining the remaining inputs. The prior driver and verdicts are preserved in Git. Run `python3 -B EVIDENCE/discovery-attempt-16/replay.py /tmp/replay16.json --full /tmp/rows16.json` and compare its receipt to [receipt.json](receipt.json). The full ledger retains the original verdict, source fixture, launch evaluator, input hashes, classification and diagnostic reasons.

There are 25 PASS, 41 FAIL, 78 UNVERIFIED and eight OBSERVE among 152 retained sessions. All classifications agree with attempt 15. Compared with the original launch classifications, 42 PASS become UNVERIFIED, 28 PASS become FAIL, 14 FAIL become UNVERIFIED, two UNVERIFIED become PASS, two UNVERIFIED become FAIL and one TIMEOUT becomes UNVERIFIED. Two early sessions lack their complete raw streams. The final 50 include 24 PASS, five FAIL, 19 UNVERIFIED and two OBSERVE. These include 12 completions and 12 stops. The Codex root profile has two unmodified bridge positives and the independent collision run 4 as a third automatic root session with the merged bridge. Manual 10 is a separate fallback. Claude has three standard positives each at root and subdirectory. No mandatory case requires another live launch. [Exact per-profile witnesses and limits](../discovery-attempt-11/README.md)

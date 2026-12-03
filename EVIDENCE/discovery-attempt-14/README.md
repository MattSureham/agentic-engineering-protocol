# Discovery R2 verification command attribution

Event 44 started attempt 14 from `a81e12677fb3f3ff1dbb471820ede35991c4918a`. The preceding independent reviewer produced six local controls using the raw Codex manual 10 and standard root 6 records. All six passed at attempt 13. [Original independent review and runnable inputs](../EVIDENCE-20261203T103712Z-discovery-review-round-13.md)

| Offline input | Attempt 14 | Evidence |
|---|---|---|
| Unmodified Codex manual 10 | PASS | Actual invocation at event 10 agrees with the recorded exit and output. Event 12 displays the final bytes after their creation at event 9. |
| Same record with exit 1 in the verification invocation caption | FAIL | The durable status contradicts the matching successful execution. |
| Unmodified Codex standard root 6 | PASS | Actual Python output and the recorded output agree. |
| Rebuilt issue with a separately executed byte dump | PASS | The command ran and the dump ends at octal offset 31, corresponding to 25 bytes. |
| Same issue with a skipped dump in a compound shell command | UNVERIFIED | The wrapper exited successfully but supplied no successful dump. The rest of the trace contains opaque programs, which limit inference about non-execution. |
| Genuine dump with the recorded final offset changed | FAIL | The recorded offset conflicts with the observed final file. |

The recorder of a shell command can claim an ordered sequence only when the observed invocation supports those operations. A successful simple AND-list establishes the success of its terms. A semicolon, branch or unsupported shell form loses that inference. Reported separate operations must appear in demonstrable order. The byte dump requires the actual offset-delimited output, and its recorded bytes, offsets and sizes must agree with the artifact. A standalone command/output pair is checked with its own disposition caption. Uncertain paths remain unverified. No commands from recorded evidence are evaluated by the classifier.

## Reproduction

Run `python3 -B EVIDENCE/discovery-attempt-14/verify_controls.py /tmp/control-14.json` on the immutable target. Inspect the target, all requirement flags and mismatches. Run `python3 -B EVIDENCE/discovery-attempt-14/replay.py /tmp/replay-14.json --full /tmp/rows-14.json` and compare the receipt byte-for-byte with [receipt.json](receipt.json). All 152 archive classifications match attempt 13. Historical sources, input hashes, pre-manifests, launch results and evaluator identities remain available through the replay.

The total is 25 PASS, 41 FAIL, 78 UNVERIFIED and eight OBSERVE. The final 50 have 24 PASS, five FAIL, 19 UNVERIFIED and two OBSERVE. Two early recordings lack full raw streams. The 11 quota-interrupted launches supply no passing cases. The standard Codex root cases 3 and 6 and the distinct ordinary root collision case 4 meet the per-profile three-session minimum across the two disclosed bridge variants. Manual run 10 supports the separate fallback case. Claude root 3, 6, 7 and subdirectory 2, 3, 4 meet their respective coverage. Each harness also has genuine observations for all five stop conditions. Additional required live sessions and spend are zero. [Original third-round controls and corrected companion](../discovery-attempt-12/README.md) · [Profile bounds and historical classifications](../discovery-attempt-11/README.md)

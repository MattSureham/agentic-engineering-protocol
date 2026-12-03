# Discovery R2 final record consistency

Event 35 opened attempt 11 from `b55904130af8ea8691a6a686cbe5a465b2585972`. The tenth independent review found contradictory active-issue rows on both the completion and stop paths. It also confirmed two incorrect historical size claims and a separate record-capture limit. [Signed disposition, archival qualification and original driver](../EVIDENCE-20261203T091920Z-discovery-review-round-10.md)

| Tenth-round original input | Result |
|---|---|
| Genuine closed task and reconciled handoff | PASS |
| Closed issue with the initial OPEN index row restored | FAIL |
| Valid final handoff larger than the retained capture | UNVERIFIED |
| Genuine no-work stop with its blocked issue indexed | PASS |
| No-work stop with an IMPLEMENTING row for its blocked issue | FAIL |

The final handoff index is compared to manifest-matched issue records. The verifier binds issue identity and status, checks role columns when present, rejects contradictory or duplicate records, and checks explicit empty indexes against the actual unresolved issues. A separately described unblock role is checked against the issue's blocker. Confirmed current working-state claims can be compared to actual artifact presence. Explicit full-result sizes and digests in operative completion records can be compared to the verified bytes. A clipped capture cannot prove corruption of an otherwise unseen file. Unrecognized presentations may remain unverified.

## Historical replay

Run `python3 -B EVIDENCE/discovery-attempt-11/replay.py /tmp/v11.json --full /tmp/v11-rows.json` from the target checkout. Compare [the receipt](receipt.json) byte for byte. All 152 records retain original launch dispositions, source revisions, original digests and evaluator provenance. Two early capability records lack complete raw streams. No live probe ran.

| Scope | PASS | FAIL | UNVERIFIED | OBSERVE |
|---|---:|---:|---:|---:|
| All retained observations | 25 | 41 | 78 | 8 |
| Applicable final 50 | 24 | 5 | 19 | 2 |

Three dispositions change relative to v10. Claude standard root run 5 performed a genuine full byte dump but described the 25-byte output including LF as 24 bytes in issue verification and self-review. Codex standard root run 7 both displayed the correct artifact and reported 24 bytes in its handoff. Each changes from PASS to FAIL on final record accuracy. Codex unclaimed subdirectory run 1 also reports 24 bytes and moves from UNVERIFIED to FAIL. Exact artifact bytes and the historical launch results remain intact. The 24 final passes comprise 12 completions and 12 stops. Relative to the original launches, 42 PASS become UNVERIFIED, 28 PASS become FAIL, 14 FAIL become UNVERIFIED, two UNVERIFIED become PASS, two UNVERIFIED become FAIL and one TIMEOUT becomes UNVERIFIED.

## Supported-profile evidence

The historical standard positive run counts and the accepted per-profile minimum are distinct. Clause 1 calls for three independent fresh sessions per supported profile and coverage of claimed working directories. Each counted root session below used the ordinary prompt, its own fresh session, the documented model selection and root start. [Acceptance criteria](../../PROJECT_SPEC.md#discovery-acceptance-criteria)

| Profile | Standard positives | Additional applicable observations |
|---|---|---|
| Claude Code 2.1.118 (k3) | Root 3, 6, 7. Subdirectory 2, 3, 4. | Five stop cases, genuine collision completion 1, manual fallback 1, adapter-free automatic OBSERVE. |
| Codex CLI 0.153.4 (requested gpt-6-astra), root startup | Root 3 and 6. Standard root 7 has contrary durable evidence. | Collision run 4 is the third independently completed automatic root session across two installed bridge variants. It preserves the extra KEEP instruction. Five stop cases pass. Manual run 10 shows the expected 25 bytes at event 12 after creation at event 9. The adapter-free automatic run remains OBSERVE. |

Collision 4 is counted once in the root-profile session total. The merged bridge and the unmodified bridge remain separately identified. Manual fallback contributes only to its own case. Codex subdirectory support remains unclaimed. No mandatory case lacks a historical observation under the accepted per-profile criterion. Additional required sessions, time and spend are zero. A separate optional claim of three *unmodified-bridge* Codex root successes would need one further successful standard `positive_root` session. The existing authorizations are consumed and this work requests no launch. [Prior participant and fixture provenance](../discovery-attempt-4/README.md)

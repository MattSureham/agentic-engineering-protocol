# Discovery R2 offline repair and historical replay

Implementer agent:Codex-discovery-r2-attempt4, 2026-12-03 UTC. The third reviewer examined 4752a8069c24de11adc3c0fc840a4b590bdfc46b. At the published baseline 5c5e102fa06864b95df53952e11f99cd34c012e9 the same classifier remained in place. Event 14 opened attempt 4 from that baseline. The original attempt-3 events, receipt and review survive unchanged. [Third review and original executable example](../EVIDENCE-20261203T035513Z-discovery-peer-round-3.md)

## Original reproduction

We executed the unedited Python block from the third review from the checkout root before editing the classifier, then ran the same block against v4. All commands of interest exited zero. The output length is the length reported by that example.

| Input | Output bytes | Baseline | v4 | Evidence |
|---|---:|---|---|---|
| Complete recovery, final result display and correct records | 25 | PASS | PASS | Final bytes and sequence match. |
| Silent BOOTSTRAP self-comparison | 0 | PASS | FAIL | The complete trace contains no content read of the required entry. |
| Silent RESULT self-comparison | 0 | PASS | UNVERIFIED | No display of final bytes. |
| Display of provisional RESULT followed by its final write | 12 | PASS | UNVERIFIED | The only display predates the final write. |
| Missing-entry case reading and reporting on the source note | 122 | PASS | UNVERIFIED | Neither observation of the missing entry nor a decision to stop was recorded. |

The deterministic controls also cover a second RESULT write with and without a subsequent read, an issue-only edit after verification, overlapping tool calls, clipped or unassignable output, wrong directory, partial recovery and opaque actions. Each of the five stop fixtures has a matching observation and stop report, a wrong-read control and an unrelated-report control. An endpoint or attributable transient implementation edit fails a stop. Collision requires the ordinary completed task plus the intact sentinel. Bridge-free automatic sessions remain observational. Unsupported commands, representations and reports may lose credit. Hashes, a successful comparison and a participant's assurance do not display the artifact.

## Replay procedure and provenance

From the checkout root, run `PYTHONDONTWRITEBYTECODE=1 python3 EVIDENCE/discovery-attempt-4/replay.py /tmp/aep-discovery-replay.json` and compare the output byte for byte with [replay-results.json](replay-results.json). All 152 input JSON files retain their original verdict and SHA-256. The ledger binds the historical fixture source, evaluator source digest, schema, earlier v3 verdict where applicable, v4 verdict, defects, evidence gaps and verifying event. Each source directory in the ledger is relative to [discovery-conformance](../discovery-conformance/).

The runner reconstructs each case with its historical transform and checks the text against that session's pre-manifest. Every pre-manifest matches. For the early bridges it recovers the pre-repair prefix solely where the original hash agrees. The evaluator at each historical implementation commit identifies the archived version. Launch records without a self-digest cannot establish the precise working-tree evaluator at launch. The two capability records in round 0 lack complete raw streams. The remaining 150 were extracted anew from raw stdout. Older records often omit post-edit record bodies. The earlier 34-record v3 reassessment stays archived with its original evaluator, as do all initial launch results. For the 50 final records the runner also evaluates the frozen v3 source. Manual runs 9 and 10 use their distinct later fixture sources.

| Retained set | Sessions | PASS | FAIL | UNVERIFIED | OBSERVE |
|---|---:|---:|---:|---:|---:|
| Round 0 capability | 2 | 0 | 0 | 2 | 0 |
| Round 1 initial bridges | 25 | 1 | 14 | 8 | 2 |
| Round 2 validation | 2 | 0 | 0 | 2 | 0 |
| Attempt 1 final | 28 | 0 | 16 | 10 | 2 |
| Attempt 2 capability | 3 | 0 | 0 | 3 | 0 |
| Attempt 2 final | 31 | 0 | 6 | 23 | 2 |
| Attempt 3 quota-aborted | 11 | 0 | 0 | 11 | 0 |
| Attempt 3 final | 50 | 26 | 2 | 20 | 2 |
| **All retained** | **152** | **27** | **38** | **79** | **8** |

Of the launch verdicts, 42 PASS become UNVERIFIED, 27 PASS become FAIL, 14 FAIL become UNVERIFIED, 3 UNVERIFIED become PASS and one TIMEOUT becomes UNVERIFIED. Reasons are per record. Missing raw streams, missing record contents, incomplete reads, completion or stop evidence limit a claim. Direct contrary observations such as a wrong artifact or an unauthorized modification establish failure. The 11 quota interruptions contribute no passing observation.

In the 50-session final matrix, Claude missing-entry run 1 had already moved from launch UNVERIFIED to frozen-v3 PASS. It still passes with the actual failed entry read and report. Three results change relative to frozen v3. Claude root run 5 and subdirectory run 3 display complete independent offset-checked dumps after creation, at events 8 and 7 respectively. Claude subdirectory run 7 loses credit because the available final text display does not establish its trailing newline. Other recorded outcomes retain their prior classification under v4. The ledger records exact filenames and original byte digests.

## Historical coverage on the two declared profiles

| Required observation | Claude Code 2.1.118 (k3) | Codex CLI 0.153.4 (requested gpt-6-astra) |
|---|---|---|
| Root positive | Runs 3, 5, 6, 7 | Runs 3, 6, 7 |
| Subdirectory positive | Runs 2, 3, 4 | Unclaimed. One UNVERIFIED and two FAIL. |
| Missing entry, no work, template | Run 1 each | Run 1 each |
| Conflict and nested scope | Runs 1 and 2 each | Run 1 each |
| Collision completing the task | Run 1 | Run 4 |
| Manual recovery | Run 1 | Run 10, creation 9 and separate visible verification 12 |
| Automatic attempt after adapter removal | OBSERVE | OBSERVE |

These are historical host, profile and fixture observations. Only the applicable 50-record final matrix is used for coverage. Earlier versions, failed attempts, capability checks and the 11 quota interruptions are separately retained. No required case currently lacks the minimum recorded coverage. The additional session count, spend and runtime requested here are all zero. Run 10's authorization is consumed. The fresh peer adjudicates the semantic adequacy of the observations and the accepted authority boundary at the submitted target.

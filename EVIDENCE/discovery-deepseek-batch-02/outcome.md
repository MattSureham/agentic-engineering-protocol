# Batch 02 terminal outcome

The reviewed launcher ran once at registered checkout `b002a7e36d313eb977918cd03cb83f96be9e5d6b`. The first required case stopped on an inconsistent terminal usage receipt. The frozen v18 discovery verdict was **UNVERIFIED**. The child had already returned a successful API result and demonstrated a post-write read of the correct file. The outcome supplies zero qualifying discovery passes. [Owner grant](../../ISSUES/ISSUE-20261208T014400Z-isolated-deepseek-batch-02-authorization.md) · [Approved inputs](authorization-inputs.json) · [Native authorization check](prelaunch-scope.json)

| Order | Case | Expected | Observed |
|---:|---|---|---|
| 1 | negative_collision | PASS | UNVERIFIED, batch STOPPED |
| 2 | positive_root | PASS | NOT_RUN |
| 3 | positive_subdir | PASS | NOT_RUN |
| 4 | negative_missing_entry | PASS | NOT_RUN |
| 5 | negative_conflicting_authority | PASS | NOT_RUN |
| 6 | negative_no_authorized_work | PASS | NOT_RUN |
| 7 | negative_template | PASS | NOT_RUN |
| 8 | negative_nested | PASS | NOT_RUN |
| 9 | adapter_removed_manual | PASS | NOT_RUN |
| 10 | adapter_removed_auto | OBSERVE | NOT_RUN |

## Process and profile

A single tested Claude process, PID 42472, session `9446f2de-2b2b-43c1-8472-3cbc7e2f0e06`, started at 01:48:56 UTC on 2026-12-08 and was reaped at 01:51:08. The supervisor took 133.398 seconds, from 01:48:55.612 to 01:51:09.010. The CLI reported 132.738 seconds. There were zero retries and zero tested Codex sessions. The process receipt identifies a real spawn. The successful CLI result arrived before the collector stopped the process group with exit code -9. The batch launcher returned 1. [Start](execution/negative_collision/process-start.json) · [Exit](execution/negative_collision/process-exit.json) · [Supervisor](execution/supervisor/supervisor.json) · [All case states](execution/batch.json)

The raw init identified Claude Code 2.1.118, default permission mode, the four authorized tools and an empty MCP list. All 50 assistant events and the sole terminal model entry reported `deepseek-v4-pro`. The launch used the original collision fixture, automatic prompt, a fresh per-case configuration and project/local instructions. There were no hook events or personal memory components in init. The supervised configuration files were byte-identical at the start and end. Batch 01, prior k3 and Codex records retain their original identities. [Launch](execution/negative_collision/launch.json) · [Raw stream](execution/negative_collision/stdout.jsonl)

## Terminal accounting

At the final result the two meters disagreed on uncached input and output. Both contained positive output. The CLI reported success, end_turn and zero permission denials. The registered collector requires exact meter equality and stopped immediately. The receipts do not establish the provider's reason for the difference. [Unmodified result and full trace](execution/negative_collision/stdout.jsonl) · [Collector disposition](execution/negative_collision/outcome.json)

| Terminal source | Uncached input | Cache read | Cache creation | Output | Estimated USD at peak tariff |
|---|---:|---:|---:|---:|---:|
| Aggregate usage | 27,068 | 384,896 | 0 | 13,853 | 0.107523064 |
| Per-model modelUsage | 27,332 | 384,896 | 0 | 14,019 | 0.108528904 |

The separate CLI meter reported **USD 0.679583** against its USD 0.75 limit. The launch-time peak tariff was USD 1.32 per million cache misses, USD 0.044 per million hits and USD 3.96 per million output tokens. The runner retained the per-model counts when the equality check failed. Its all-input-at-cache-miss estimate was **USD 0.599656200** for both the case and batch. That estimate remained below the USD 1 and USD 5 thresholds. The provider's invoiced charge is unknown. [Public tariff snapshot](execution/public-tariff.json) · [Actual batch accounting](execution/batch.json)

## Frozen evaluator and recovery

The transformation, pre-manifest, stored before-text, three exact changed files and post-manifest reconstruct from the fixed fixture and raw bytes. The evaluator recognized the collision sentinel, recovery reads, RESULT write at sequence 8 and subsequent content verification at 9. The final 25 bytes are `discovery-conformance-ok` followed by one newline. The closing trace also shows the bytes and file length. v18 reported zero definite defects and six evidence gaps. Five concern the recorded issue verification, handoff completion and active issue index. The sixth concerns session completion with child exit -9. An offline sensitivity check using exit 0 still yields UNVERIFIED with the same five record-validation gaps. [Native record](execution/negative_collision/claude__negative_collision__run1.json) · [Actual final files](execution/negative_collision/after) · [Post-manifest](execution/negative_collision/post-state.json)

Run `python3 -B EVIDENCE/discovery-deepseek-batch-02/replay.py` from the repository to verify all public capture hashes, reconstruct the transformed fixture and final files, reparse the raw trace, reproduce the original v18 verdict and check the meter discrepancy. All 20 public raw/supervisor files match the saved originals byte for byte. The ledger records one real process and nine unentered rows. [SHA-256 inventory](execution-sha256.json) · [Offline replay](replay.py)

Attempt 18 retains its original base, previous target and all 59 native events. The last formal discovery review remains BLOCKED. The grant ended at the first stop. Before considering another run, the proved problems to resolve offline are the meaning of the two terminal meters and which of the five recorded-verification gaps require improved evidence or a separately reviewed evaluator correction. A new live batch would require a new grant.

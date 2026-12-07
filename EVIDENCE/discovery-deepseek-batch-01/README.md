# Claude Code 2.1.118 DeepSeek discovery batch 01

[The resource decision](../../ISSUES/ISSUE-20261207T060721Z-deepseek-discovery-batch-authorization.md) records the owner's instruction, cost limits and terminal conditions. [freeze.json](freeze.json) identifies the immutable evaluator and fixture revision, template blobs, per-case initial manifests, exact prompts, tools and ordered outcomes. The captured preparation results are [launcher checks](preparation-checks.json), [native offline replay](preparation-native-offline.json) and [reference tariff](preparation-tariff.json). Every proposed case was NOT_RUN at the freeze.

## Recovery

From any clone, read the entire frozen evaluator and fixture with these commands. Its source digest and the fixture tree ID must match the freeze.

```sh
git show 05d6671b92ab004d87c32d9dc0d1b0ef61daf2e1:tests/probe_discovery.py | shasum -a 256
git rev-parse 05d6671b92ab004d87c32d9dc0d1b0ef61daf2e1:tests/fixtures/discovery/adopted_repo
git archive 05d6671b92ab004d87c32d9dc0d1b0ef61daf2e1 tests/probe_discovery.py tests/fixtures/discovery/adopted_repo protocol/PROMPTS.md protocol/PROJECT_SPEC.md > /tmp/aep-discovery-05d6671-inputs.tar
```

The actual [batch launcher](launcher/deepseek/batch.py), [stream/Git helpers](launcher/prepare-05d6671-kimi.py.txt) and [offline verifier](launcher/deepseek/verify_offline.py) are preserved byte-for-byte. The helper's historical entry point is inactive when imported. The launcher reads the fixture by Git object from the recorded original host checkout. It starts the tested agent in a fresh temporary repository. Reconstructing the original host also requires its recorded Claude binary build, Python 3.11, the host provider lock, private DeepSeek account configuration and normal local permission/instruction loading. A clone contains the public configuration and all inputs needed for offline verification. Credentials belong to the host.

For this batch the coordinator invoked the single prepared installation using `/opt/homebrew/bin/python3.11 -B /Users/matthew/Projects/aep-claude-preparation-05d6671/deepseek/batch.py --execute`. The persistent batch directory provides an exclusive one-shot reservation. A copied launcher must never be used to replay the live grant. The native v18 classifier, receipt/profile verdict, CLI cost, usage-derived tariff estimates and independently verified outcomes retain separate meanings. Supplier billing requires a provider statement. Offline coordination and reviewers are outside the tested-session count.

## Terminal outcome

The coordinator ran the frozen launcher once from registered checkout `3ed17a7d05f571a2991765958b9bd492735a5b01`. The supervisor began at 2026-12-07T06:12:27.208Z and finished at 06:12:27.718Z. Its measured wall time was 0.510 seconds and its exit code was 1. The single confirmed Claude process used the fresh root collision fixture and the exact ordinary prompt. There were zero tested Codex sessions, retries and later launches. The case timestamps have one-second resolution. [Supervisor receipt](execution/supervisor/supervisor.json) · [launch record and argv](execution/negative_collision/launch.json) · [case ledger](execution/batch.json)

| Order | Case | Expected | Actual |
|---|---|---|---|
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

The real stream contains a SessionStart hook start, its error response and a Claude init. The same session ID appears in all three events. Init reports Claude 2.1.118, requested model `deepseek-v4-pro`, the four approved tools and the expected default permissions. The sole difference across the frozen host fields was the `memoryd` service, which reported `failed` where the launcher requires `connected`. The guard ended the process group (recorded exit −9). No assistant event, tool use or terminal result arrived. The v18 evaluator reports `UNVERIFIED` with the gap “session ended before any implementation outcome.” All 15 initial file digests survived unchanged. The post-state lists zero changed records. A provider-served model and qualifying collision behavior remain unverified. [Raw stream](execution/negative_collision/stdout.jsonl) · [native evaluation](execution/negative_collision/claude__negative_collision__run1.json) · [before contents](execution/negative_collision/pre-contents.json) · [after manifest](execution/negative_collision/post-state.json)

The hook's own stderr reports a missing `libsimdjson.30.dylib` for Homebrew Node 22.22.0_1. Read-only inspection found the dylib with major version 38 installed and confirmed that both `memoryctl` and `memory-mcp` resolve through this Node interpreter. The init status and the shared interpreter support the same explanation for MCP startup. Its subprocess stderr was unavailable. Preparation had checked the profile and launcher but missed this interpreter dependency in the actual hook. Host dependency repair and offline verification of both clients remain outstanding. This batch's authority ended at the first terminal stop. [Host inspection](host-linkage.json) · [frozen guard](launcher/deepseek/batch.py)

| Meter | Observation |
|---|---|
| Claude CLI | `--max-budget-usd 0.75` was present. There is no terminal `total_cost_usd`. |
| DeepSeek usage estimate | No assistant tokens or terminal model usage arrived. The accumulator for received token records is 0 nano-USD. Actual session cost cannot be estimated from these receipts. The USD 1/5 thresholds and USD 1 launch reserve governed the instruction. |
| Provider billing | No provider invoice or attributable billing statement was observed. |

The launcher captured the public tariff before the case. The USD 3.74 planning reference contributes nothing to this ledger. Historical Codex and k3 observations keep their recorded profile identities. The DeepSeek batch produced zero required passes and zero adapter-removed automatic observations. Attempt 18 retains event 59 and its original base. Last formal milestone review round 18 remains BLOCKED. [Public tariff receipt](execution/public-tariff.json) · [receipt and stop](execution/negative_collision/outcome.json) · [round 18](../EVIDENCE-20261203T120436Z-discovery-review-round-18.md)

The following command rebuilds the fixture from immutable Git objects, verifies its full contents and both manifests, checks the raw receipts and host gate, and calls the original v18 classifier offline.

```sh
python3 -B EVIDENCE/discovery-deepseek-batch-01/replay.py
```

The separate [independent outcome review](outcome-review.md) covers the stopped result at `56587819dbc5418a9e6ecb2fde4d7c58152102e0`. [Offline verification](offline-validation.json) records 110 discovery tests and 246 full-suite tests at that same revision. [Historical scope verification](terminal-scope.json) covers the two signed DeepSeek effects and the prior three k3 effects.

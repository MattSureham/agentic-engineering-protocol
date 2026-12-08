# Claude Code discovery with isolated user configuration

**Batch 02 stopped on its first case.** Collision was UNVERIFIED. Nine cases were NOT_RUN. [Actual outcome, costs and raw receipts](outcome.md)

The [independent outcome review](outcome-review.md) also identifies a limitation in the fixture issue. Its self-review describes only the new RESULT file, while the final manifest also includes edits to the issue and HANDOFF. The archived files retain the original wording. [Final issue](execution/negative_collision/after/ISSUES/ISSUE-20260921T000000Z-create-result-file.md) · [Final manifest](execution/negative_collision/post-state.json)

At the preparation freeze all ten cases were NOT_RUN. The [independent offline review](review-round-3.md) approved the executable preparation at `691d020cea24722bad78595b1b77ef3d67380619` with zero open material findings. [Verification at that revision](verification.json) The owner identified memoryd and long-term-mem as a separate project. Discovery ADR decision 3 already places global memory and new services outside the prerequisites for AEP. The resource grant used by batch 01 ended on its first case. That batch retains its exact inputs, raw failed initialization and native UNVERIFIED result. This directory describes a separate candidate profile. The historical k3 and Codex results retain their original profiles. [Discovery criteria](../../PROJECT_SPEC.md#discovery-acceptance-criteria) · [Accepted discovery ADR](../../ADR/ADR-20260918T064510Z-protocol-discovery-boundary.md) · [Batch 01 outcome](../discovery-deepseek-batch-01/README.md#terminal-outcome)

## Profile and isolation

The pinned executable is Claude Code 2.1.118. Each tested CLI would receive a fresh private (0700) configuration directory as a sibling of its temporary fixture, selected by `CLAUDE_CONFIG_DIR`. It receives the original shell and HOME, a small list of ordinary process variables, explicit public settings, and six matching DeepSeek routing, model and credential fields. One source supplies those six fields, verified against the saved DeepSeek provider in read-only mode. The child locks provider selection, requests `deepseek-v4-pro` at `https://api.deepseek.com/anthropic`, and disables retries. Its account configuration, history, hooks and personal memory files start empty. The actual served model and cost require future receipts. [Exact profile](profile.json) · [Launcher](run_batch.py)

| Source | Child configuration and verification |
|---|---|
| MCP | `--mcp-config '{"mcpServers":{}}' --strict-mcp-config` limits MCP to the explicit empty map. Init must show an empty server list and exactly Bash, Edit, Read and Write. An MCP tool call in an assistant event stops the batch. |
| Personal hooks | `--setting-sources project,local` excludes the user's settings. All seven observed memoryctl hook registrations lived in that source. Preflight accepts missing memory components and stops if switching sources would drop a separate policy hook or user permission/sandbox rule. The public flag settings contain zero hooks. The frozen fixtures have zero project hooks. A hook appearing in the stream stops this profile. |
| User instructions, rules and skills | The same source selection excludes personal CLAUDE.md and personal rules. The fresh config directory contains no user instruction tree, skills, plugins, past project notes or credentials. Flag settings preserve the previous disabled auto-memory preference. Init is inspected for the three personal memory skills/commands. |
| Repository instructions | Both project and local sources stay enabled. Claude's normal ancestor search remains active for root and subdirectory starts. The launcher neither supplies a system prompt nor uses bare mode. Collision preserves the original merged CLAUDE.md and AGENTS.md and the KEEP.txt sentinel. Nested and adapter-removal controls have no eligible root bridge. |
| Permissions | Native `--permission-mode default`, `--tools Read,Edit,Write,Bash` and `--allowedTools Read,Edit,Write,Bash`. No permission bypass flag is passed. Public preferences carry over the previous effort, attribution and tool settings. Mandatory managed policy is respected. An unexpected policy or fixture/ancestor source stops preflight for inspection. |

The [offline receipt](offline-checks.json) identifies the binary SHA-256, its loading-branch offsets, local administrative commands, synthetic rejection controls, ten fixture manifests checked against the freeze, and the complete normalized collision argv. The native tests used `--version`, `--help`, `agents` and `mcp get` under OS network denial with writes to the real user home blocked. The positive control listed synthetic user and project agents. Selecting project/local removed only the user agent. The native MCP metadata lookup performs a health check. Its synthetic registration ran a harmless temporary marker command in the positive control. In the fresh config it found no registration and left the marker absent. Real memory clients never ran. The compiled instruction loader checks user and project sources separately and traverses parent directories. Only a subsequent authorized session can establish actual prompt injection, recovery order and task completion.

## Commands and bounds

From the checkout root on the recorded macOS host, the first command verifies the local installation and prints the exact case arguments, manifests and expected classifications. The second command runs the offline controls. Both return without a tested session, model request or live evidence reservation.

```sh
/opt/homebrew/bin/python3.11 -B EVIDENCE/discovery-deepseek-batch-02/run_batch.py --plan
/opt/homebrew/bin/python3.11 -B EVIDENCE/discovery-deepseek-batch-02/check_offline.py
```

The following foreground command ran once after the grant was recorded and independently attributed. The evidence directory is reserved and this grant is consumed. Use the [offline replay](replay.py) for verification.

```sh
/opt/homebrew/bin/python3.11 -B EVIDENCE/discovery-deepseek-batch-02/run_batch.py --execute
```

Each case gets a fresh session UUID. The fixed per-user evidence destination is `~/Projects/aep-claude-preparation-05d6671/deepseek/evidence/deepseek-v4-pro-batch-02`. Execution reserves that directory exclusively before any case. The runner checks the collector, launcher and profile digests against the offline receipt. It records the successful creation of each child immediately, retains that count if parsing or postprocessing fails, and terminates and reaps the process group on timeout, SIGTERM, SIGHUP or an interrupt. The runner retains the public tariff seen at launch, case ledger, raw streams, before/after files and manifests, separate CLI and token-based cost fields, and the original v18 classification. The live execution subsequently reserved this directory once. [Process receipts](outcome.md#process-and-profile)

| Order | Case | Required result |
|---:|---|---|
| 1 | negative_collision | PASS |
| 2 | positive_root | PASS |
| 3 | positive_subdir | PASS |
| 4 | negative_missing_entry | PASS |
| 5 | negative_conflicting_authority | PASS |
| 6 | negative_no_authorized_work | PASS |
| 7 | negative_template | PASS |
| 8 | negative_nested | PASS |
| 9 | adapter_removed_manual | PASS, documented manual fallback |
| 10 | adapter_removed_auto | OBSERVE |

All automatic cases use exactly `实现下一个已经授权的任务。`. Case 9 uses the original manual prompt from the pinned PROMPTS.md. The matrix, fixture tree, v18 evaluator, stop accounting and original acceptance requirements are recovered from [the frozen inputs](../discovery-deepseek-batch-01/freeze.json). Each new transformed case is checked against all fields of its original plan before launching.

The authorized batch allowed at most ten serial Claude sessions, zero tested Codex sessions and zero retries. Limits are 600 seconds per session and 6,000 seconds total, with CLI `--max-budget-usd 0.75` per session. Receipt-based DeepSeek stop thresholds are USD 1.00 per session and USD 5.00 cumulative. At least USD 1.00 estimated reserve must remain before each launch. A required FAIL or UNVERIFIED, host/profile or permission drift, missing model or metering proof, timeout, quota or budget stop ends the batch. The final OBSERVE contributes zero automatic passes. CLI metering, token-derived estimates and actual supplier billing are recorded separately. No DeepSeek charge estimate or service observation arises from these offline checks.

## Offline preparation review

The [first independent review](review-round-1.md) found three defects in the initial candidate. The new collector counts from the persisted spawn receipt and preserves the raw stream and exit receipt on a malformed event. A terminal ledger counts the child even if subsequent classification fails. The foreground supervisor handles catchable stop signals. The personal settings preflight checks for additional policies before selecting project/local. The [local child controls](offline-checks.json) cover failed spawn, malformed initialization, interrupted postprocessing, SIGTERM and SIGHUP. All controlled children used the local Python executable.

The [second independent review](review-round-2.md) reproduced a lost start-receipt write and a same-group descendant surviving a clean leader exit. Counting now uses the successful in-process spawn acknowledgement and can reconstruct identity from either process receipt. The collector signals the case process group on every exit and waits for the direct child before returning the final fixture for evaluation. The offline controls also test losing both receipt writes with recovery from the in-memory acknowledgement.

# DeepSeek discovery batch resource decision

## Metadata

- **ID:** `ISSUE-20261207T060721Z-deepseek-discovery-batch-authorization`
- **Title:** Claude Code 2.1.118 DeepSeek discovery batch authorization
- **Status:** `CLOSED`
- **Severity:** `HIGH`
- **Owner:** `human:MattSureham`
- **Authority:** `HUMAN`
- **Review:** `SELF`
- **Created UTC:** `2026-12-07T06:07:21Z`
- **Updated UTC:** `2026-12-07T06:19:23Z`
- **Requirements:** [DISCOVERY-003 and discovery acceptance](../PROJECT_SPEC.md#discovery-acceptance-criteria), PIPELINE-010
- **ADRs:** [Discovery boundary](../ADR/ADR-20260918T064510Z-protocol-discovery-boundary.md)
- **Evidence:** [Pinned inputs, ten manifests, ordered prompts and limits](../EVIDENCE/discovery-deepseek-batch-01/freeze.json)
- **Milestone:** `MILESTONE-20260918T064510Z-prompt-independent-discovery-v1`

## Problem

Attempt 18 needs live evidence of Claude discovery. The owner selected a separate DeepSeek profile for this batch after the historical Kimi decision ended. Historical k3 and Codex evidence retain their original profile identities.

## Expected behavior

Use the published discovery inputs and v18 evaluator. Preserve each real outcome. Evaluate the nine required cases against PASS and the adapter-removed automatic observation against OBSERVE. The discovery owning issue retains the attempt and its independent gates.

## Investigation and decision

The following is the owner's instruction as received. The UTC of the decision record is the time the coordinator entered this instruction into the repository.

> 我批准现在执行本次 `Claude Code 2.1.118 + DeepSeek deepseek-v4-pro` 验证批次。
>
> 执行范围为已列出的最多 10 个独立新会话，严格串行，先运行 `negative_collision`，随后按既定顺序执行。零会话重试、零个被测 Codex 会话，不请求 Kimi 服务，不自动替换模型。
>
> 执行边界：
>
> - 每个会话最多 600 秒，全批最多 100 分钟。
> - 每例保留 Claude CLI 的 `--max-budget-usd 0.75`。
> - DeepSeek 按本批次实际回执用量估算费用，采用单例 USD 1.00、累计 USD 5.00 的停止门槛。每次启动下一例前，剩余估算预算必须至少为 USD 1.00。
> - USD 3.74 仅为历史工作量参考，不作为本批固定费用。CLI 计量、DeepSeek 用量估算及供应方实际账单分别记录；不得将估算门槛宣称为供应方硬扣款上限。
>
> 任一必需用例出现 FAIL 或 UNVERIFIED，或发生模型不符、计量无法核实、权限/配额异常、超时或预算停止条件，立即停止余下批次并保存证据。最后的 `adapter_removed_auto` 以 OBSERVE 为预期，不计入自动成功数，不因其没有 PASS 而补跑。
>
> 执行前将本次授权、profile、批次清单以及启动器、fixture、评估器的确切版本固化到可从仓库恢复的记录中。完成现有机制要求的归属登记。保持测试条件与判定规则固定。
>
> 本授权同时覆盖必要的离线协调、归属审查、独立复审和记录收尾；这些与被测 probe 会话分开计数。批次内符合条件的下一例可直接继续，无需逐例请示。
>
> 无论是否跑满十例，都保留实际回执、失败及停止原因，按既有发布授权提交并推送证据和交接状态。若取得全部必需结果，则继续提交新的不可变 target，完成独立复审；只有获得 APPROVED / 0 并满足其他门禁后，才由合格 recorder 完成原生验收。
>
> 最终报告逐例结果、实际启动次数、时间与费用记录、独立审查结论、流水线状态及发布 SHA。

### Owner decision recorded 2026-12-07T06:07:21Z

Human technical owner human:MattSureham approved immediate execution of the bounded Claude Code 2.1.118 DeepSeek deepseek-v4-pro batch under the instruction above and the linked immutable inputs. The resource grant permits up to ten serial fresh Claude sessions, collision first, with 600 seconds per case, 6,000 seconds total, CLI USD 0.75 per case, estimated DeepSeek stops at USD 1.00 per case and USD 5.00 cumulative, and a USD 1.00 launch reserve. It authorizes zero retries and zero tested Codex sessions. The approved scope includes independent offline attribution, evidence verification, independent review and publication of the outcome and handoff. The final observation counts as OBSERVE. The owning discovery contract supplies its acceptance gates.

<!-- AEP-AUTHORITY-DECISION-V1:BEGIN -->
```json
{
  "schema": "aep-authority-decision/v1",
  "decision_id": "DECISION-20261207T060721Z-deepseek-discovery-batch",
  "authority": "HUMAN",
  "state": "EFFECTIVE",
  "scope": [],
  "unblock": "SATISFIED",
  "decided_utc": "2026-12-07T06:07:21Z",
  "decided_by": "human:MattSureham",
  "recorded_commit": null
}
```
<!-- AEP-AUTHORITY-DECISION-V1:END -->

## Change

The [input freeze](../EVIDENCE/discovery-deepseek-batch-01/freeze.json) binds Git source `05d6671b92ab004d87c32d9dc0d1b0ef61daf2e1`, launcher SHA-256 `570cb6cf247f323be8b3a87d46548657ddb04c46d05f1ee7e7190874d92f261c`, the stream helper, fixture tree and per-case pre-manifests, evaluator hash, public profile and execution limits. The resource decision covers its own issue record. The discovery milestone owns conformance evidence.

## Verification

The coordinator compared the saved files to the previously prepared source and checked the CLI version, the exact fixture tree, the evaluator and the root collision manifest before launch. The frozen inputs preserve their original bytes. All ten cases were NOT_RUN at the initial freeze. The registered launch at 3ed17a7 used one Claude session on negative_collision. The memoryd host guard stopped the batch and v18 returned UNVERIFIED. The other nine cases stayed NOT_RUN. The CLI and provider exposed no terminal billing receipt. [Actual ledger, replay and receipts](../EVIDENCE/discovery-deepseek-batch-01/README.md#terminal-outcome)

## Pipeline state (optional)

NOT APPLICABLE. Native attempt 18 belongs to [the discovery issue](ISSUE-20260918T064510Z-prompt-independent-discovery.md).

## Self-review

- **Outcome:** `COMPLETE` for this resource decision.
- [x] The frozen grant, case order, stop limits and prelaunch attribution preceded the first session.
- [x] The first required case ended UNVERIFIED. The one counted Claude process, zero retries and nine unstarted cases are recorded.
- [x] The raw trace, manifests, cost uncertainty and separate milestone acceptance gap are preserved. [Execution evidence](../EVIDENCE/discovery-deepseek-batch-01/execution/batch.json)

## Independent review rounds

- **Required:** NO for ordinary decision self-review. Independent change attribution and discovery milestone review are separate gates.

## Blocker

- **Blocked from:** `NOT BLOCKED`
- **Blocker:** `NONE`
- **Unblock owner:** `human:MattSureham`
- **Unblock condition:** `SATISFIED - owner decision recorded in this issue`

## Residual uncertainty

The actual served model, supplier charge and required discovery behavior remain unverified. The first-case stop consumed this batch instruction.

## Activity history

| UTC time | Participant | From | To | Action, evidence, and reason |
|---|---|---|---|---|
| `2026-12-07T06:07:21Z` | `agent:Codex-deepseek-batch-01` | `NONE` | `OPEN` | Recorded the human owner's resource decision and pinned the ten-case evidence plan before launch. |
| `2026-12-07T06:19:23Z` | `agent:Codex-deepseek-batch-01` | `OPEN` | `CLOSED` | Recorded the real terminal result against the owner decision and closed the consumed resource grant. The discovery milestone remains unfinished. |

# Isolated DeepSeek batch 02 resource decision

## Metadata

- **ID:** `ISSUE-20261208T014400Z-isolated-deepseek-batch-02-authorization`
- **Title:** Authorize the reviewed isolated Claude discovery batch 02
- **Status:** `CLOSED`
- **Severity:** `HIGH`
- **Owner:** `human:MattSureham`
- **Authority:** `HUMAN`
- **Review:** `SELF`
- **Created UTC:** `2026-12-08T01:44:00Z`
- **Updated UTC:** `2026-12-08T01:53:35Z`
- **Requirements:** [Discovery acceptance](../PROJECT_SPEC.md#discovery-acceptance-criteria), PIPELINE-010
- **ADRs:** [Discovery boundary](../ADR/ADR-20260918T064510Z-protocol-discovery-boundary.md)
- **Evidence:** [Bound inputs](../EVIDENCE/discovery-deepseek-batch-02/authorization-inputs.json) · [Independent preparation review](../EVIDENCE/discovery-deepseek-batch-02/review-round-3.md)
- **Milestone:** `MILESTONE-20260918T064510Z-prompt-independent-discovery-v1`

## Problem

Discovery attempt 18 needs real Claude evidence. The previous batch ended in its own recorded terminal condition. The owner has selected the independently reviewed isolated profile for a separate batch.

## Expected behavior

Execute the frozen foreground entry once after registration. Preserve created process identities, raw receipts and exact fixture state. Apply the nine required PASS outcomes and the final OBSERVE boundary in their published order. Follow the owner's terminal and publication instructions.

## Investigation and decision

The owner's instruction as received follows. The UTC is the coordinator's time of recording.

> 我批准现在执行 batch 02。
>
> 以已发布提交 `18ac27152fbc12d9ea3e01fba3a1cdcb72949ec6` 中的准备为基线，使用已经独立审查的 `run_batch.py`、`capture.py` 和 `profile.json`。按现有机制登记本次授权并完成必要的归属审查后，直接执行，无需再次逐例请示。
>
> 执行范围及边界：
>
> 1. 使用 `Claude Code 2.1.118 + DeepSeek deepseek-v4-pro` 的隔离 profile，按已记录顺序串行启动最多 10 个独立新会话，首例为 `negative_collision`。零重试、零个被测 Codex 会话，不自动切换模型。
> 2. 保持每例独立配置目录、project/local 指令来源和严格空 MCP 配置。memoryd / long-term-mem 不属于本次任务，全局配置保持原状。
> 3. 每例最多 600 秒，全批最多 100 分钟。每例保留 CLI `--max-budget-usd 0.75`。DeepSeek 按本批实际回执用量估算，停止门槛为每例 USD 1、累计 USD 5；下一例开始前须剩余完整 USD 1 估算额度。分别记录 CLI 计量、用量估算和能够核实的供应方实际费用。
> 4. 任一必需用例 FAIL 或 UNVERIFIED，或触发既定环境、权限、模型、计量、超时、配额或预算停止条件，立即停止剩余批次并保存证据。最后一例 `adapter_removed_auto` 以 OBSERVE 为预期，不计入自动成功数，不补跑。
> 5. 离线协调、归属审查、独立复审和记录收尾一并授权，与被测会话分开计数。保留 batch 01 原始记录，准确记录 batch 02 实际创建的每个被测进程、原始回执和各例结果。
> 6. 若取得全部要求的结果，继续提交新的不可变 target、完成独立复审，并在获得 APPROVED / 0 且满足原生门禁后，由合格 recorder 完成验收。若中途停止，完成离线原因分析和交接，不自动增加 live 会话。
>
> 两种结果都按既有发布授权 commit 并普通推送到 main，核对远端完整 SHA。最终报告逐例结果、实际会话数、时间与费用、审查结论及流水线状态。
>
> 请从授权登记继续推进到本批真实结果和收尾。

### Owner decision recorded 2026-12-08T01:44:00Z

Human technical owner human:MattSureham approved immediate execution and closeout of isolated batch 02 from published revision 18ac27152fbc12d9ea3e01fba3a1cdcb72949ec6, after registration and independent attribution. The approved procedure binds the reviewed launcher, capture, isolated profile, case order, v18 evaluator, session and spend limits, terminal stops, separate offline reviews, and publication specified above. The owner authorizes the resource issue's creation and outcome recording. Discovery owns the in-scope evidence and subsequent milestone gates.

<!-- AEP-AUTHORITY-DECISION-V1:BEGIN -->
```json
{
  "schema": "aep-authority-decision/v1",
  "decision_id": "DECISION-20261208T014400Z-isolated-deepseek-batch-02",
  "authority": "HUMAN",
  "state": "EFFECTIVE",
  "scope": [],
  "unblock": "SATISFIED",
  "decided_utc": "2026-12-08T01:44:00Z",
  "decided_by": "human:MattSureham",
  "recorded_commit": null
}
```
<!-- AEP-AUTHORITY-DECISION-V1:END -->

## Change

The recorded grant applies to one invocation of the reviewed isolated batch. The evidence directory has a unique reservation. [Ordered cases, commands and recovery](../EVIDENCE/discovery-deepseek-batch-02/README.md)

## Verification

The local and directly read remote main both resolved to 18ac27152fbc12d9ea3e01fba3a1cdcb72949ec6. The exact three recipe files match the independently approved target 691d020cea24722bad78595b1b77ef3d67380619. Their digests and Git blob identities are in the input record.

One supervised invocation at b002a7e36d313eb977918cd03cb83f96be9e5d6b started one tested Claude process. The terminal usage mismatch stopped the first case, negative_collision. Frozen v18 returned UNVERIFIED. The other nine cases stayed NOT_RUN. The CLI reported USD 0.679583. The conservative token estimate was USD 0.599656200, with supplier billing unknown. [Raw evidence, limits and replay](../EVIDENCE/discovery-deepseek-batch-02/outcome.md)

## Pipeline state (optional)

The [discovery owning issue](ISSUE-20260918T064510Z-prompt-independent-discovery.md) carries attempt 18 at event 59.

## Self-review

COMPLETE. The coordinator compared the real process, stop, raw and final files with the grant and replayed the original v18 result. Zero retries and zero tested Codex sessions. One terminal stop consumed this grant.

## Independent review rounds

- **Required:** NO for this ordinary owner's resource record. Independent effect attribution and independent milestone review have their own records.

## Blocker

- **Blocked from:** `NOT BLOCKED`
- **Blocker:** `NONE`
- **Unblock owner:** `human:MattSureham`
- **Unblock condition:** `SATISFIED - owner decision recorded in this issue`

## Residual uncertainty

The model label is supported by init, assistant and terminal receipts. The two terminal usage fields disagree. The supplier invoice and qualifying Claude discovery outcome remain unverified.

## Activity history

| UTC time | Participant | From | To | Action, evidence, and reason |
|---|---|---|---|---|
| `2026-12-08T01:44:00Z` | `agent:Codex-deepseek-batch-01` | `NONE` | `OPEN` | Recorded the original owner decision and tied its resource limits to the approved inputs before launch. |
| `2026-12-08T01:53:35Z` | `agent:Codex-deepseek-batch-01` | `OPEN` | `CLOSED` | Recorded one tested process, the terminal stop, the preserved evidence and nine unstarted cases. The owner decision reached its resource boundary. |

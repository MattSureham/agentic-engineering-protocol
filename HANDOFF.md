# Operational Handoff

Read [`BOOTSTRAP.md`](BOOTSTRAP.md) before using this file. This is an operational index, not project truth. Reconcile it against higher-precedence artifacts and actual Git state.

## Current State

- **Snapshot updated UTC:** `2026-12-03T03:57:14Z`, agent:Codex-effect-composition.
- **Repository state:** Publication snapshot after discovery peer transition af1130f. The scope amendment is closed at its independent acceptance anchor 10f9dcc.
- **Evidence cutoff:** Scope implementation 9b8587c APPROVED/0. Discovery target 4752a80 received CHANGES_REQUIRED/1 at its third peer review.
- **External checks:** Publication base verified at fa9a54a. Consult the current remote reference before resuming.
- **Stale when:** HEAD, working changes, upstream reference, owning issues, contract, evidence or pending task state differ. Reconcile before acting.

Discovery attempt 3 is CHANGES_REQUIRED on target 4752a8069c24de11adc3c0fc840a4b590bdfc46b with its original base and digest. Four verified entries account for all 94 outside effects. The reviewer verified the historical run-10 PASS and identified one open finding in the discovery evidence classifier. Milestones 1–4 are accepted; order 6 has not started. No live execution is scheduled.

## Active Issues

| Issue | Status | Severity | Owner | Authority | Review | Summary | Evidence or unblock condition |
|---|---|---|---|---|---|---|---|
| [`ISSUE-20260918T064510Z-prompt-independent-discovery`](ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md) | `IMPLEMENTING` | `HIGH` | `agent:Codex-discovery-authority` | `HUMAN` | `INDEPENDENT` | Attempt 3 returned CHANGES_REQUIRED. Discovery R2 remains open. | [Discovery review and resolution conditions](EVIDENCE/EVIDENCE-20261203T035513Z-discovery-peer-round-3.md). |
| [`ISSUE-20260922T073608Z-codex-quota-authorization`](ISSUES/ISSUE-20260922T073608Z-codex-quota-authorization.md) | `OPEN` | `HIGH` | `human:MattSureham` | `HUMAN` | `SELF` | Recorded bounded batch and subsequent single-session authorizations consumed; later run-10 outcome supersedes the old coverage-gap summary | No further Codex launch without new owner authority; old submission sentence superseded by scope-refusal/machine state |
| [`ISSUE-20260923T013206Z-pipeline-blocked-exit`](ISSUES/ISSUE-20260923T013206Z-pipeline-blocked-exit.md) | `OPEN` | `HIGH` | `human:MattSureham` | `HUMAN` | `INDEPENDENT` | Blocked-exit amendment approved, implemented (`47a0cb4`), and independent review round 1 APPROVED (0 open material findings); milestone resumed | Ordinary issue closure; [round-1 evidence](EVIDENCE/EVIDENCE-20260924T011904Z-blocked-exit-review-round-1.md) |
| [`ISSUE-20260817T021218Z-autonomy-demonstration`](ISSUES/ISSUE-20260817T021218Z-autonomy-demonstration.md) | `INVESTIGATING` | `HIGH` | `ClaudeCode/root` | `HUMAN` | `INDEPENDENT` | Unattended demonstration retained, not started | Order 6 after discovery; AUTHORIZED attempt 0, original lifecycle evidence conditions unchanged |
| [`ISSUE-20260806T013907Z-concurrent-writer-guarantees`](ISSUES/ISSUE-20260806T013907Z-concurrent-writer-guarantees.md) | `BLOCKED` | `MEDIUM` | `UNASSIGNED` | `HUMAN` | `INDEPENDENT` | Non-cooperating concurrent writers | New owner-approved failure model/specification |
| [`ISSUE-20260806T013907Z-authenticated-identity-approval`](ISSUES/ISSUE-20260806T013907Z-authenticated-identity-approval.md) | `BLOCKED` | `MEDIUM` | `UNASSIGNED` | `HUMAN` | `INDEPENDENT` | Authenticated identity/approval | New owner-approved trust model/specification/ADR |
| [`ISSUE-20260806T013907Z-large-scale-coordination`](ISSUES/ISSUE-20260806T013907Z-large-scale-coordination.md) | `BLOCKED` | `LOW` | `UNASSIGNED` | `HUMAN` | `INDEPENDENT` | Large-scale coordination | New owner-approved scale contract |
| [`ISSUE-20260806T013907Z-external-tracker-integration`](ISSUES/ISSUE-20260806T013907Z-external-tracker-integration.md) | `BLOCKED` | `LOW` | `UNASSIGNED` | `HUMAN` | `INDEPENDENT` | External tracker integration | New owner-approved authority/synchronization contract |


## Next Action

Begin the next authorized discovery fix attempt for R2 and bind the offline classifier to the actual entry contents, final result and case-specific stop evidence. See the [third discovery review](EVIDENCE/EVIDENCE-20261203T035513Z-discovery-peer-round-3.md).

## Recent Activity

| UTC | Participant | Activity |
|---|---|---|
| 2026-12-03T03:56:15Z | agent:Codex-discovery-peer-20261203 | Returned the verified target to CHANGES_REQUIRED with one discovery R2 finding. The real run-10 result stands. |
| 2026-12-03T03:45:10Z | agent:Codex-effect-composition | Submitted attempt 3 at 4752a80 after all 32 removal controls refused. The pipeline recorded PASS. |
| 2026-12-03T03:42:04Z | agent:Codex-history-peer-20261203 | Certified 71 scope and 11 recovery effects. The separate tree oracle matched all 94 outside effects. |
| 2026-12-03T03:40:16Z | agent:Codex-composition-peer | Cumulative ordinary scope review APPROVED/0 on 9b8587c. |
| 2026-12-03T03:30:06Z | agent:Codex-r5-side-review | Approved canonical SELF repair aa08a2d after two intermediate requests for changes. |
| 2026-12-03T03:03:56Z | agent:Codex-effect-composition | Reopened scope issue against published fa9a54a. |
| 2026-12-03T02:30:31Z | agent:Codex-scope-repair | Published earlier ordinary approvals and the 205-test verification. |
| 2026-12-03T02:16:00Z | agent:Codex-scope-repair | Recorded owner approval for independent exact-change attribution. |
| 2026-10-13T01:28:02Z | agent:Codex-scope-review-20261013 | Fifth review returned R2, R3 and R5 for repair. |
| 2026-10-12T04:03:20Z | agent:ClaudeCode-discovery-fix-3 | Implemented the round-4 historical binding changes. |
| 2026-10-12T01:57:58Z | agent:Codex-scope-review-20261012 | Documented the fourth review and its historical scope counterexamples. |

## Archived Summary

Compaction source SHA-256 `e6a860c247c52221bea4964215465dbf754cf08731dde60197a467cbda091d1f`. The full previous operational snapshot is recoverable at `10f9dccd63bd99712d19a47774b451af910fcd73:HANDOFF.md`. [Verification and reproduction](EVIDENCE/effect-composition/verification.md) and [cumulative scope review](EVIDENCE/effect-composition/composition-review.md).

The complete 950-line handoff and earlier archive index are preserved by `git show 7a894a102e39bcf488936ab7bbedbbbc60cbaac3:HANDOFF.md`. Source SHA-256 a06353d233ac817d2f96a37413b3d9f5f0e25d03167b403c24a0f88734e4a063. The ten newest prior entries remain verbatim above. Older discovery runs, closed issues, terminal tasks, publications and prior compactions are indexed in that immutable snapshot. Current unresolved work is indexed above and detailed in its owning issue.

# Operational Handoff

Read [`BOOTSTRAP.md`](BOOTSTRAP.md) before using this file. This is an operational index, not project truth. Reconcile it against higher-precedence artifacts and actual Git state.

## Current State

- **Snapshot updated UTC:** `2026-12-03T03:47:40Z`, agent:Codex-effect-composition.
- **Repository state:** Follow-up worktree `repair/effect-composition` based on published `fa9a54a`. The ordinary scope issue is closed at its verified review anchor 10f9dcc.
- **Evidence cutoff:** Scope implementation 9b8587c APPROVED/0; both actual ordinary assessments recorded against 10f9dcc.
- **External checks:** Direct origin/main matched `fa9a54af729f3ea12b37225f78ac9f69a4802708` this session.
- **Stale when:** HEAD, working changes, upstream reference, owning issues, contract, evidence or pending task state differ. Reconcile before acting.

Discovery attempt 3 is AWAITING_PEER_REVIEW on target 4752a8069c24de11adc3c0fc840a4b590bdfc46b with its original base and digest. Four verified entries account for all 94 outside effects. Run 10 remains the historical live evidence. Milestones 1–4 are accepted; order 6 has not started. No live execution is scheduled.

## Active Issues

| Issue | Status | Severity | Owner | Authority | Review | Summary | Evidence or unblock condition |
|---|---|---|---|---|---|---|---|
| [`ISSUE-20260918T064510Z-prompt-independent-discovery`](ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md) | `REVIEW` | `HIGH` | `agent:Codex-discovery-authority` | `HUMAN` | `INDEPENDENT` | Attempt 3 submitted at 4752a80, discovery conformance awaits independent review | [Submission verification](EVIDENCE/EVIDENCE-20261203T034510Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-3.json). |
| [`ISSUE-20260922T073608Z-codex-quota-authorization`](ISSUES/ISSUE-20260922T073608Z-codex-quota-authorization.md) | `OPEN` | `HIGH` | `human:MattSureham` | `HUMAN` | `SELF` | Recorded bounded batch and subsequent single-session authorizations consumed; later run-10 outcome supersedes the old coverage-gap summary | No further Codex launch without new owner authority; old submission sentence superseded by scope-refusal/machine state |
| [`ISSUE-20260923T013206Z-pipeline-blocked-exit`](ISSUES/ISSUE-20260923T013206Z-pipeline-blocked-exit.md) | `OPEN` | `HIGH` | `human:MattSureham` | `HUMAN` | `INDEPENDENT` | Blocked-exit amendment approved, implemented (`47a0cb4`), and independent review round 1 APPROVED (0 open material findings); milestone resumed | Ordinary issue closure; [round-1 evidence](EVIDENCE/EVIDENCE-20260924T011904Z-blocked-exit-review-round-1.md) |
| [`ISSUE-20260817T021218Z-autonomy-demonstration`](ISSUES/ISSUE-20260817T021218Z-autonomy-demonstration.md) | `INVESTIGATING` | `HIGH` | `ClaudeCode/root` | `HUMAN` | `INDEPENDENT` | Unattended demonstration retained, not started | Order 6 after discovery; AUTHORIZED attempt 0, original lifecycle evidence conditions unchanged |
| [`ISSUE-20260806T013907Z-concurrent-writer-guarantees`](ISSUES/ISSUE-20260806T013907Z-concurrent-writer-guarantees.md) | `BLOCKED` | `MEDIUM` | `UNASSIGNED` | `HUMAN` | `INDEPENDENT` | Non-cooperating concurrent writers | New owner-approved failure model/specification |
| [`ISSUE-20260806T013907Z-authenticated-identity-approval`](ISSUES/ISSUE-20260806T013907Z-authenticated-identity-approval.md) | `BLOCKED` | `MEDIUM` | `UNASSIGNED` | `HUMAN` | `INDEPENDENT` | Authenticated identity/approval | New owner-approved trust model/specification/ADR |
| [`ISSUE-20260806T013907Z-large-scale-coordination`](ISSUES/ISSUE-20260806T013907Z-large-scale-coordination.md) | `BLOCKED` | `LOW` | `UNASSIGNED` | `HUMAN` | `INDEPENDENT` | Large-scale coordination | New owner-approved scale contract |
| [`ISSUE-20260806T013907Z-external-tracker-integration`](ISSUES/ISSUE-20260806T013907Z-external-tracker-integration.md) | `BLOCKED` | `LOW` | `UNASSIGNED` | `HUMAN` | `INDEPENDENT` | External tracker integration | New owner-approved authority/synchronization contract |


## Next Action

Review the immutable discovery target 4752a80 against the accepted criteria, historical host evidence and verified exclusions.

## Recent Activity

| UTC | Participant | Activity |
|---|---|---|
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

Compaction source SHA-256 `e6a860c247c52221bea4964215465dbf754cf08731dde60197a467cbda091d1f`. The full previous operational snapshot is recoverable at `10f9dccd63bd99712d19a47774b451af910fcd73:HANDOFF.md`. [Cumulative scope review](EVIDENCE/effect-composition/composition-review.md).

The complete 950-line handoff and earlier archive index are preserved by `git show 7a894a102e39bcf488936ab7bbedbbbc60cbaac3:HANDOFF.md`. Source SHA-256 a06353d233ac817d2f96a37413b3d9f5f0e25d03167b403c24a0f88734e4a063. The ten newest prior entries remain verbatim above. Older discovery runs, closed issues, terminal tasks, publications and prior compactions are indexed in that immutable snapshot. Current unresolved work is indexed above and detailed in its owning issue.

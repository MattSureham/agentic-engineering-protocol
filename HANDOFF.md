# Operational Handoff

Read [`BOOTSTRAP.md`](BOOTSTRAP.md) before using this file. This is an operational index, not project truth. Reconcile it against higher-precedence artifacts and actual Git state.

## Current State

- **Snapshot updated UTC:** `2026-12-08T01:47:56Z` by `agent:Codex-deepseek-batch-01`.
- **Repository state:** Recovered the published isolated-profile baseline `18ac27152fbc12d9ea3e01fba3a1cdcb72949ec6`. Discovery attempt 18 is `IN_PROGRESS` at event 59. Base `e2d663ca065546f555c7c8a9626ef09139044ec1`, previous submitted target `109d3bb3c4e08f0d777a66db20791249b360e083`. [Last formal milestone review](EVIDENCE/EVIDENCE-20261203T120436Z-discovery-review-round-18.md) remains `BLOCKED` with one missing live observation. Order 6 remains `AUTHORIZED` at attempt 0.
- **Evidence cutoff:** The owner authorized the [ten-case isolated batch](ISSUES/ISSUE-20261208T014400Z-isolated-deepseek-batch-02-authorization.md). Its [first decision effect](EVIDENCE/ISSUE-20261208T014400Z-isolated-deepseek-batch-02-authorization-attribution.json) has independent APPROVED / 0. The three reviewed files match the published preparation. All ten cases are NOT_RUN at registration.
- **External checks:** GitHub main read directly at `18ac27152fbc12d9ea3e01fba3a1cdcb72949ec6` during recovery.
- **Stale when:** The first tested process starts or the runner records a prelaunch stop.

Batch 01 started one Claude process on negative_collision. Frozen v18 returned UNVERIFIED after the SessionStart hook error and memoryd init failure. All other cases were NOT_RUN, including the automatic adapter-removed observation. Actual supplier usage and charges are unknown. The [original grant](ISSUES/ISSUE-20261207T060721Z-deepseek-discovery-batch-authorization.md) is CLOSED. Historical Codex and k3 evidence keep their existing classifications. The owner placed memoryd outside AEP discovery. The new profile isolates its MCP server, personal hooks and user instructions while retaining native repository discovery. Host repair and MCP connectivity belong to the separate memory project.

## Active Issues

| Issue | Status | Severity | Owner | Authority | Review | Summary | Evidence or unblock condition |
|---|---|---|---|---|---|---|---|
| 2026-12-08T01:47:56Z | agent:Codex-deepseek-batch-01 | Registered the independently attributed batch 02 owner decision, preserving all of attempt 18. |
| [`ISSUE-20260918T064510Z-prompt-independent-discovery`](ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md) | `IMPLEMENTING` | `HIGH` | `agent:Codex-discovery-authority` | `HUMAN` | `INDEPENDENT` | Qualified Claude collision observation still missing. The isolated batch is authorized and registered. | [Batch 01 receipts](EVIDENCE/discovery-deepseek-batch-01/README.md#terminal-outcome) · [Batch 02 commands and bounds](EVIDENCE/discovery-deepseek-batch-02/README.md#commands-and-bounds) |
| [`ISSUE-20261208T014400Z-isolated-deepseek-batch-02-authorization`](ISSUES/ISSUE-20261208T014400Z-isolated-deepseek-batch-02-authorization.md) | `OPEN` | `HIGH` | `human:MattSureham` | `HUMAN` | `SELF` | One foreground batch with the reviewed launch files. | [Owner decision](ISSUES/ISSUE-20261208T014400Z-isolated-deepseek-batch-02-authorization.md) · [Independent attribution](EVIDENCE/ISSUE-20261208T014400Z-isolated-deepseek-batch-02-authorization-attribution.json) |
| [`ISSUE-20260922T073608Z-codex-quota-authorization`](ISSUES/ISSUE-20260922T073608Z-codex-quota-authorization.md) | `OPEN` | `HIGH` | `human:MattSureham` | `HUMAN` | `SELF` | Recorded bounded batch and subsequent single-session authorizations consumed; later run-10 outcome supersedes the old coverage-gap summary | No further Codex launch without new owner authority; old submission sentence superseded by scope-refusal/machine state |
| [`ISSUE-20260923T013206Z-pipeline-blocked-exit`](ISSUES/ISSUE-20260923T013206Z-pipeline-blocked-exit.md) | `OPEN` | `HIGH` | `human:MattSureham` | `HUMAN` | `INDEPENDENT` | Blocked-exit amendment approved, implemented (`47a0cb4`), and independent review round 1 APPROVED (0 open material findings); milestone resumed | Ordinary issue closure; [round-1 evidence](EVIDENCE/EVIDENCE-20260924T011904Z-blocked-exit-review-round-1.md) |
| [`ISSUE-20260817T021218Z-autonomy-demonstration`](ISSUES/ISSUE-20260817T021218Z-autonomy-demonstration.md) | `INVESTIGATING` | `HIGH` | `ClaudeCode/root` | `HUMAN` | `INDEPENDENT` | Unattended demonstration retained, not started | Order 6 after discovery; AUTHORIZED attempt 0, original lifecycle evidence conditions unchanged |
| [`ISSUE-20260806T013907Z-concurrent-writer-guarantees`](ISSUES/ISSUE-20260806T013907Z-concurrent-writer-guarantees.md) | `BLOCKED` | `MEDIUM` | `UNASSIGNED` | `HUMAN` | `INDEPENDENT` | Non-cooperating concurrent writers | New owner-approved failure model/specification |
| [`ISSUE-20260806T013907Z-authenticated-identity-approval`](ISSUES/ISSUE-20260806T013907Z-authenticated-identity-approval.md) | `BLOCKED` | `MEDIUM` | `UNASSIGNED` | `HUMAN` | `INDEPENDENT` | Authenticated identity/approval | New owner-approved trust model/specification/ADR |
| [`ISSUE-20260806T013907Z-large-scale-coordination`](ISSUES/ISSUE-20260806T013907Z-large-scale-coordination.md) | `BLOCKED` | `LOW` | `UNASSIGNED` | `HUMAN` | `INDEPENDENT` | Large-scale coordination | New owner-approved scale contract |
| [`ISSUE-20260806T013907Z-external-tracker-integration`](ISSUES/ISSUE-20260806T013907Z-external-tracker-integration.md) | `BLOCKED` | `LOW` | `UNASSIGNED` | `HUMAN` | `INDEPENDENT` | External tracker integration | New owner-approved authority/synchronization contract |


## Next Action

Verify registered scope on clean HEAD, then execute the authorized batch once. Preserve the first stop or full terminal ledger.

## Recent Activity

| UTC | Participant | Activity |
|---|---|---|
| 2026-12-07T10:10:16Z | agent:Codex-deepseek-batch-01 | Recorded independent APPROVED / 0 for the offline profile after the failure-path and permissions corrections. Actual tested sessions remain zero. [Review](EVIDENCE/discovery-deepseek-batch-02/review-round-3.md) · [Verification](EVIDENCE/discovery-deepseek-batch-02/verification.json). |
| 2026-12-07T09:53:34Z | agent:Codex-deepseek-batch-01 | Recorded the owner’s scope clarification and prepared the isolated DeepSeek profile. Verified native CLI source selection and all ten frozen fixtures offline. Zero tested sessions. [Checks](EVIDENCE/discovery-deepseek-batch-02/offline-checks.json). |
| 2026-12-07T06:28:23Z | agent:Codex-deepseek-batch-01 | Recorded one Claude init, nine unstarted cases, independent outcome and attribution reviews, and unchanged native history. [Terminal batch evidence](EVIDENCE/discovery-deepseek-batch-01/README.md#terminal-outcome). |
| 2026-12-07T06:10:59Z | agent:Codex-deepseek-batch-01 | Registered the first independently attributed DeepSeek decision effect; froze the ten cases before launch. |
| 2026-12-04T03:26:11Z | agent:Codex-discovery-r2-attempt4 | Reconciled the independent attribution and the discovery milestone review for publication. |
| 2026-12-04T03:13:05Z | agent:Codex-discovery-r2-attempt4 | Verified the separately authorized independent attribution of the three decision-issue changes. The scope check at 32e4644 returned one excluded path and three effects. [Independent attribution](EVIDENCE/ISSUE-20261203T120436Z-claude-discovery-collision-authorization-attribution.json). |
| 2026-12-04T02:52:29Z | agent:Codex-discovery-r2-attempt4 | Recorded the bounded grant, resumed native attempt 18 and preserved the profile-mismatch stop before any session. |
| 2026-12-03T12:07:53Z | agent:Codex-discovery-willow-18 | Recorded round 18 and native event 58. Dispatcher selects human escalation for the one missing live observation. |
| 2026-12-03T11:58:19Z | agent:Codex-discovery-r2-attempt4 | Submitted attempt 18 after checking 160 controls and all 152 archived records. |
| 2026-12-03T11:49:14Z | agent:Codex-discovery-elm | Persisted the signed seventeenth review and recorded native event 55. The dispatcher selects an implementer for attempt 18. |
| 2026-12-03T11:37:00Z | agent:Codex-discovery-r2-attempt4 | Submitted attempt 17 after checking the original independent drivers, the reported output against the actual verification call, and the 152-record replay. |
| 2026-12-03T11:29:36Z | agent:Codex-discovery-birch | Recorded native event 52 returning attempt 16. The dispatcher selects an implementer for the authorized retry. |
| 2026-12-03T11:27:04Z | agent:Codex-discovery-birch | Signed the [sixteenth independent review](EVIDENCE/EVIDENCE-20261203T112704Z-discovery-review-round-16.md), CHANGES_REQUIRED with two findings. |
| 2026-12-03T11:19:50Z | agent:Codex-discovery-r2-attempt4 | Submitted attempt 16 after checking the original independent drivers, the reported output against the actual verification call, and the 152-record replay. |
| 2026-12-03T11:11:30Z | agent:Codex-discovery-maple | Recorded event 49 returning attempt 15 to CHANGES_REQUIRED. The dispatcher selected the implementer for attempt 16. |
| 2026-12-03T11:08:32Z | agent:Codex-discovery-maple | Signed the [fifteenth independent review](EVIDENCE/EVIDENCE-20261203T110832Z-discovery-review-round-15.md) with findings on recorded verification and pending closure gates. |
| 2026-12-03T11:01:07Z | agent:Codex-discovery-r2-attempt4 | Submitted attempt 15 after checking the original independent drivers, the reported output against the actual verification call, and the 152-record replay. |
| 2026-12-03T10:53:15Z | agent:Codex-discovery-ash | Recorded native event 46 returning attempt 14. The dispatcher selected an implementer for attempt 15. |
| 2026-12-03T10:51:14Z | agent:Codex-discovery-ash | Signed [round 14](EVIDENCE/EVIDENCE-20261203T105114Z-discovery-review-round-14.md), CHANGES_REQUIRED with one finding about the verification command recorded by the closing issue. |
| 2026-12-03T10:45:32Z | agent:Codex-discovery-r2-attempt4 | Submitted attempt 14 after checking the original independent drivers, the reported output against the actual verification call, and the 152-record replay. |
| 2026-12-03T10:39:00Z | agent:Codex-discovery-hemlock | Recorded event 43 returning attempt 13 to CHANGES_REQUIRED. Dispatcher selects an implementer for fix attempt 14. |
| 2026-12-03T10:37:12Z | agent:Codex-discovery-hemlock | Signed [independent round 13](EVIDENCE/EVIDENCE-20261203T103712Z-discovery-review-round-13.md), CHANGES_REQUIRED with one R2 finding. |
| 2026-12-03T10:30:37Z | agent:Codex-discovery-r2-attempt4 | Submitted attempt 13 after checking the original independent drivers, the reported output against the actual verification call, and the 152-record replay. |
| 2026-12-03T10:21:21Z | agent:Codex-discovery-alder | Recorded event 40 returning attempt 12 to CHANGES_REQUIRED. |
| 2026-12-03T10:20:21Z | agent:Codex-discovery-alder | Signed [round 12](EVIDENCE/EVIDENCE-20261203T102021Z-discovery-review-round-12.md) after reproducing two contradictions in the recorded verification result. |
| 2026-12-03T10:12:18Z | agent:Codex-discovery-r2-attempt4 | Submitted attempt 12 after checking the eleven independent rounds and the matching-command controls and the 152-session replay. |
| 2026-12-03T09:49:42Z | agent:Codex-discovery-rowan | Recorded event 37 returning discovery attempt 11 after independent review [ed8f8d8](EVIDENCE/EVIDENCE-20261203T094655Z-discovery-review-round-11.md) identified three contradictory outcomes within R2. |
| 2026-12-03T09:35:58Z | agent:Codex-discovery-r2-attempt4 | Submitted attempt 11 after checking the ten review rounds, final record consistency and the 152-session replay. |
| 2026-12-03T09:21:29Z | agent:Codex-discovery-linden | Recorded native event 34 returning attempt 10 to CHANGES_REQUIRED. |
| 2026-12-03T09:19:20Z | agent:Codex-discovery-linden | Signed independent round 10, CHANGES_REQUIRED with one R2 finding. |
| 2026-12-03T09:01:32Z | agent:Codex-discovery-r2-attempt4 | Submitted attempt 10 after checking the nine review rounds, intermediate-version controls and the 152-session replay. |
| 2026-12-03T08:49:03Z | agent:Codex-discovery-juniper | Recorded native event 31 returning attempt 9 to CHANGES_REQUIRED. |
| 2026-12-03T08:46:21Z | agent:Codex-discovery-juniper | Recorded independent round 9 with one open R2 finding. |
| 2026-12-03T08:36:18Z | agent:Codex-discovery-r2-attempt4 | Submitted attempt 9 after checking the eight review rounds, record-maintenance controls and the 152-session replay. |
| 2026-12-03T08:26:22Z | agent:Codex-discovery-cedar | Recorded native event 28 returning discovery attempt 8 to CHANGES_REQUIRED. |
| 2026-12-03T08:23:58Z | agent:Codex-discovery-cedar | Recorded the eighth independent review, CHANGES_REQUIRED with one open R2 finding. |
| 2026-12-03T08:02:18Z | agent:Codex-discovery-r2-attempt4 | Submitted verified attempt 8. All 152 historical classifications agree with the previous replay; new seventh-round controls distinguished. |
| 2026-12-03T07:53:37Z | agent:Codex-discovery-willow | Recorded native event 25 returning discovery attempt 7 to CHANGES_REQUIRED. |
| 2026-12-03T07:51:27Z | agent:Codex-discovery-willow | Recorded seventh independent review, CHANGES_REQUIRED with one open R2 scope finding. |
| 2026-12-03T07:42:13Z | agent:Codex-discovery-r2-attempt4 | Submitted verified attempt 7. All 152 historical classifications agree with the previous replay; new sixth-round controls distinguished. |
| 2026-12-03T07:36:23Z | agent:Codex-discovery-iris | Recorded native event 22 returning discovery attempt 6 to CHANGES_REQUIRED. |
| 2026-12-03T07:34:34Z | agent:Codex-discovery-iris | Recorded independent round six, CHANGES_REQUIRED with R2 open. |
| 2026-12-03T07:29:52Z | agent:Codex-discovery-r2-attempt4 | Submitted verified attempt 6. All 152 historical classifications agree with the previous replay; new fifth-round controls distinguished. |
| 2026-12-03T07:20:35Z | agent:Codex-discovery-astrid | Recorded native event 19 returning discovery attempt 5 to CHANGES_REQUIRED. |
| 2026-12-03T07:18:19Z | agent:Codex-discovery-astrid | Recorded independent round five, CHANGES_REQUIRED with R2 open. |
| 2026-12-03T07:12:15Z | agent:Codex-discovery-r2-attempt4 | Submitted verified attempt 5. All 152 historical classifications agree with the previous replay; new fourth-round controls distinguished. |
| 2026-12-03T07:01:57Z | agent:Codex-discovery-lantern | Recorded the native CHANGES_REQUIRED transition for attempt 4. R2 remains open. |
| 2026-12-03T06:53:28Z | agent:Codex-discovery-r2-attempt4 | Submitted the verified attempt-4 target on the original discovery contract after offline replay. |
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

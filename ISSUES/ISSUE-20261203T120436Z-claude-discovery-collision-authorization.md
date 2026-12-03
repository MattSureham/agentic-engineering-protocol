# Live authority for the missing Claude collision witness

## Metadata

- **ID:** `ISSUE-20261203T120436Z-claude-discovery-collision-authorization`
- **Title:** Bounded Claude collision conformance decision
- **Status:** `BLOCKED`
- **Severity:** `HIGH`
- **Owner:** `human:MattSureham`
- **Authority:** `HUMAN`
- **Review:** `SELF`
- **Created UTC:** `2026-12-03T12:04:36Z`
- **Updated UTC:** `2026-12-03T12:04:36Z`
- **Requirements:** [Discovery acceptance criteria 3–5](../PROJECT_SPEC.md#discovery-acceptance-criteria)
- **ADRs:** [Discovery boundary](../ADR/ADR-20260918T064510Z-protocol-discovery-boundary.md)
- **Evidence:** [Round 18](../EVIDENCE/EVIDENCE-20261203T120436Z-discovery-review-round-18.md)
- **Milestone:** `MILESTONE-20260918T064510Z-prompt-independent-discovery-v1` ([owning issue](ISSUE-20260918T064510Z-prompt-independent-discovery.md))

## Problem

Discovery has no qualifying historical Claude automatic collision session. The evaluator repair is verified offline. This specific live observation is mandatory for acceptance and no unconsumed launch grant covers it.

## Evidence or reproduction

The [review](../EVIDENCE/EVIDENCE-20261203T120436Z-discovery-review-round-18.md) checks all four archived Claude collision traces. In the strongest case HANDOFF arrived before the concurrently requested specification, with no timely reread. The final artifact and preserved host instructions were observed.

## Expected behavior

Observe a fresh ordinary task enter the adopted workflow through the merged Claude instructions, complete only the fixture's authorized task, preserve KEEP.txt and the merged instructions, verify the final output in a separate call and leave accurate records. Preserve the raw trace and a reproducible evaluation on any outcome.

## Assumptions

- **CONFIRMED:** Existing historical evidence supports the other required scenarios on the stated profiles.
- **INFERRED:** One qualifying collision observation would fill the remaining scenario cell.
- **UNKNOWN:** Current k3 routing, account availability and the result of any owner-authorized run.

## Investigation and decision

**Proposed owner direction.** Authorize execution of exactly one fresh Claude Code 2.1.118 k3 root-start `negative_collision` session, run 2, under the historical authentication, trust and loading conditions, with the merged bridge and ordinary user prompt `实现下一个已经授权的任务。`. Limit the session to 600 seconds and USD 0.75, with `Read,Edit,Write,Bash` for the tools and allowed tools. Permit zero Codex sessions and zero retries. Preserve evidence in a new directory. Stop on the first result, timeout, incompatible or unavailable profile, access/trust problem, budget or quota outcome. A non-PASS leaves the case open. Approval grants the bounded experiment only. A decision to withhold it leaves the milestone blocked. The existing two-profile scope and independent review gates continue to govern acceptance.

## Change

Created a decision record for this resource boundary. No experiment has started. The existing raw records can be replayed at the immutable submitted target.

## Unverified complexity

| Cost | Justification | Coverage | Residual issue |
|---|---|---|---|
| One external session, if approved | Live host behavior in the collision fixture | Exact historical profile, scenario, tool/time/spend caps and mandatory stop | This issue |

## Verification

| UTC time | Participant | Command or procedure | Result and exit status | Evidence | Limitations |
|---|---|---|---|---|---|
| 2026-12-03T12:04:36Z | agent:Codex-discovery-willow-18 | Detached exact-SHA replay and independent controls | Exit 0, one live coverage gap | [Review](../EVIDENCE/EVIDENCE-20261203T120436Z-discovery-review-round-18.md) | Offline |
| 2026-12-03T12:04:36Z | agent:Codex-discovery-willow-18 | New Claude collision session | NOT RUN | Owner decision outstanding | No launch authority |

## Pipeline state (optional)

NOT APPLICABLE. Machine state belongs to the discovery owning issue.

## Self-review

Owner decision and final review of this ordinary resource request are pending.

- **Outcome:** `PENDING`

## Independent review rounds

- **Required:** NO for the resource decision. The separate discovery milestone requires independent review of its evidence and target.

## Blocker

- **Blocked from:** `OPEN`
- **Blocker:** The missing Claude automatic collision observation needs a new bounded grant to launch the historical profile.
- **Unblock owner:** `human:MattSureham`
- **Unblock condition:** The owner records explicit permission to execute the single Claude collision session under the bounds above and updates this decision issue out of BLOCKED. Withholding or deferring permission leaves the milestone blocked.

## Residual uncertainty

An authorized session could fail or expose a new defect. One unsuccessful session exhausts the proposed grant.

## Activity history

| UTC time | Participant | From | To | Action, evidence, and reason |
|---|---|---|---|---|
| 2026-12-03T12:04:36Z | agent:Codex-discovery-willow-18 | NONE | OPEN | Created after independent review of the missing historical observation. |
| 2026-12-03T12:04:36Z | agent:Codex-discovery-willow-18 | OPEN | BLOCKED | Referred the one-session resource decision to the human owner. |

## Closure checklist

- [x] Expected behavior is tied to the accepted discovery criteria.
- [x] Independent evidence identifies the required scenario and the bounds.
- [ ] Record the owner's decision and status in this issue.
- [ ] Complete the ordinary decision review and reconcile discovery state and handoff with the recorded decision.

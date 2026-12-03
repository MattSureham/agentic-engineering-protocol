# Recovery of an approved attempt

## Metadata

- **ID:** `ISSUE-20261203T015710Z-recovery-handover`
- **Title:** Resume approved work and surface scope blockers
- **Status:** `CLOSED`
- **Severity:** `MEDIUM`
- **Owner:** `agent:Codex-scope-repair`
- **Authority:** `AGENT`
- **Review:** `INDEPENDENT`
- **Created UTC:** `2026-12-03T01:57:10Z`
- **Updated UTC:** `2026-12-03T02:30:31Z`
- **Requirements:** PIPELINE-005, PIPELINE-010, DISPATCH-002/003, package adoption and resume procedure
- **ADRs:** [Authorized pipeline](../ADR/ADR-20260814T015817Z-authorized-milestone-pipeline.md)
- **Evidence:** tests/test_run_dispatch.py, tests/test_run_pipeline.py
- **Milestone:** `NONE`

## Problem

Discovery attempt 3 had no submittable HEAD. Dispatch still emitted a submission command. The README advertised AUTHORIZED and repeated first-install guidance. The bound rotation label implied that a manual successor could not take over. The live handoff and checkpoint contained extensive superseded summaries.

## Expected behavior

A fresh participant recovers the same accepted scope, base, attempt and approvals. A committed scope refusal withholds the submission command. A replacement records actual contributions in the issue and remains ineligible to review or accept its work.

## Investigation and decision

The existing CLI already records the actual submission actor. A manual takeover needs an attributable activity row in the immutable target. Its participant column supplies an additional exclusion at review and acceptance; human review also examines actual Git contributions. Rotation remains bound to its selected label. Reuse the read-only scope check in dispatch. No change to the milestone contract or state format.

## Change

Updated role guidance, dispatcher, pipeline and rotation exclusion checks, adoption guide, navigation and compact operational indexes. The former snapshots are preserved verbatim in Git at 7a894a102e39bcf488936ab7bbedbbbc60cbaac3.

## Verification

The fresh-clone fixture begins an approved attempt in one checkout and finishes and submits actual work from another with an attributable handover. It checks unchanged specification bytes, digest, base and attempt and verifies refusal of self-review. Other fixtures exercise DRAFT authority refusal, dependency selection and committed out-of-scope work. All use separate local CLI processes. No new live-host inference follows from the fixture.

## Independent review rounds

- **Required:** `YES`

### 2026-12-03T02:21:23Z — agent:Codex-recovery-review-20261203

- **Reviewed target:** `841745a40f2cc7386bac483227b80d729ef3b16c`
- **Open material findings:** `1`
- **Findings:** An omitted handover row could lose the actual submission actor from role exclusions.
- **Disposition:** `CHANGES_REQUIRED`

### 2026-12-03T02:22:34Z — agent:Codex-recovery-review-20261203

- **Reviewed target:** `2dbeb8ad739997a6750e447c0a2405a3293c8e70`
- **Open material findings:** `0`
- **Scope and findings:** The durable submission actor is excluded unless explicitly submission-only; a declared handover supersedes that exception. The dispatcher, preflight, compaction and fresh-clone procedures were verified. [Independent procedures, findings and limitations](../EVIDENCE/scope-history-repair/recovery-review.md).
- **Disposition:** `APPROVED`

## Residual uncertainty

Participant labels are unauthenticated. The declared handover record assists eligibility checking; the independent reviewer still checks authorship.

## Activity history

| UTC time | Participant | From | To | Action |
|---|---|---|---|---|
| 2026-12-03T01:57:10Z | agent:Codex-scope-repair | OPEN | IMPLEMENTING | Recovered concrete dispatcher and continuity failures under explicit owner request. |
| 2026-12-03T02:16:00Z | agent:Codex-scope-repair | IMPLEMENTING | REVIEW | Committed-outside-work and handover scenarios exercised. |
| 2026-12-03T02:30:31Z | agent:Codex-scope-repair | REVIEW | CLOSED | Integrated offline suite passed 205 tests; independent recovery review APPROVED with zero material findings. |

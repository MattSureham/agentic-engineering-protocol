# Independent recovery review

## Round 1

Recorded 2026-12-03T02:21:23Z.

- Reviewer `agent:Codex-recovery-review-20261203` did not implement this changeset.
- Target `841745a40f2cc7386bac483227b80d729ef3b16c` compared with `f1dfe216104744afcb0ddf51aa3b299602a3fd24`. Authority is the recovery issue, BOOTSTRAP, PIPELINE-005 and accepted DISPATCH-002/003. Scope is manual handover, role eligibility, dispatch, downstream guidance and compaction. The attribution amendment receives its own review.
- Disposition **CHANGES_REQUIRED**, one open material finding.

The manual-handover instructions require a replacement to declare their own label in the target's Activity history. The submission gate accepts a different actor without checking for their declaration. Later eligibility checks rely entirely on matching activity rows for replacements. If a participant inadvertently omits the row or mistypes its prefix, their submission actor is still durably recorded, but dispatch and acceptance omit the contributor from their exclusion lists. Check the differing submission actor against the target's attributed handovers, or otherwise account for the durably identified contributor before selecting or accepting a review. This finding follows from inspection of the submission and review branches of `_transition` and `_handover_contributors`. Participant-label authentication and undeclared third-party Git authorship are outside this finding.

In a detached local clone, the following procedures completed on the exact target with Python 3.9.6, Git 2.50.1 and Darwin arm64.

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=tests:scripts python3 -m unittest -q test_run_dispatch test_run_rotation test_discovery
PYTHONDONTWRITEBYTECODE=1 python3 scripts/validate_protocol.py
PYTHONDONTWRITEBYTECODE=1 python3 scripts/run_dispatch.py --json
cmp protocol/README.md tests/fixtures/discovery/adopted_repo/README.md
git diff --exit-code
```

126 tests passed. Structural validation reported `package_files=10 handoffs=2`. Actual discovery dispatch returned `implementer`, `IN_PROGRESS`, an outside-scope refusal and zero expected commands. The package and downstream fixture guides were byte-identical. The clone remained unchanged.

A separate disposable fixture on `a7e7c5c5f90d9235d5644773a87bb70d550c070d`, which has identical executable files, began one attempt, added separate prescribed rows and implementation commits for `agent:second` and `agent:third`, and submitted as the latter. Its base was three commits behind its target. Rotation excluded the original implementor and both successors for review and additionally excluded the independent approving peer for recording. Both successors' recorder attempts exited 1 and retained AWAITING_PEER_REVIEW. A distinct recorder exited 0 and reached ACCEPTED. The final target corrects the former direct-parent wording and preserves this valid ancestry.

The HANDOFF has five ordered sections, one next action and all ten newest prior entries verbatim. An independent read of the original documents at `7a894a102e39bcf488936ab7bbedbbbc60cbaac3` confirmed their recorded SHA-256 values, beginning `a06353d2` and `d72dd8c1`. Label authentication, live session behavior and external publication were outside this review.

## Round 2

Recorded 2026-12-03T02:22:34Z by `agent:Codex-recovery-review-20261203`, an independent reviewer of the recovery changes. Immutable integrated target `2dbeb8ad739997a6750e447c0a2405a3293c8e70`, recovery changeset baseline `f1dfe216104744afcb0ddf51aa3b299602a3fd24`. Scope, authority, offline environment and identity limitations are as recorded in round 1. Disposition **APPROVED**, zero open material findings for the recovery changeset.

The verified attempt's durable submission event now supplies the distinct submitter label. An attributable submission-only declaration must match the current attempt and be present in the immutable target. An affirmative implementation handover takes precedence. This resolves the open contributor-omission finding. The final ancestry guidance also agrees with the tested multi-commit takeover, and the downstream README fixture matches the package.

I reran the commands in round 1 at this SHA. 127 tests passed in 15.140 seconds. Structural validation passed with ten package files and two handoffs. Actual discovery dispatch returned IN_PROGRESS, implementer, zero expected commands. The working tree of the detached clone remained unchanged.

I independently initialized four disposable DispatchRepository attempts using the exact target's test fixtures. Each began under the original label, submitted its target under a distinct successor, received an APPROVED/0 round from a separate peer and queried both dispatcher outcomes through rotation's parse_constraints. I then attempted the recorder transition under the successor's label. The table records the resulting observations.

| Immutable activity for the successor | Excluded for review | Excluded for recording | Recorder exit and issue result |
|---|---|---|---|
| No row | Yes | Yes | 1, AWAITING_PEER_REVIEW |
| Submission-only declaration for attempt 2 while attempt 1 was active | Yes | Yes | 1, AWAITING_PEER_REVIEW |
| Current submission-only declaration and affirmative implementation handover | Yes | Yes | 1, AWAITING_PEER_REVIEW |
| Current submission-only declaration alone | No | No | 0, ACCEPTED |

These are local observations of recorded labels in cooperative fixtures. Human review still determines who actually contributed. No discovery submission, live run or publication occurred.

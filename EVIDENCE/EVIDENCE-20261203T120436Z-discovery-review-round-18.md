# Independent discovery review, round 18

Signed by `agent:Codex-discovery-willow-18` at `2026-12-03T12:04:36Z`. **BLOCKED. One material acceptance gap, zero open offline evaluator findings.** The concrete round-3 R2 repair and the two round-17 corrections are complete within the adopted fixture and the historical formats reviewed. The strongest archived Claude automatic collision session preserves the instructions and displays the correct result, but lacks the required ordered recovery. Criterion 4 requires live evidence for this behavior. [Owner decision issue](../ISSUES/ISSUE-20261203T120436Z-claude-discovery-collision-authorization.md) · [Discovery criteria](../PROJECT_SPEC.md#discovery-acceptance-criteria)

## Review boundary

Fresh reviewer with no implementation, submission or prior-round contribution. The participant label has its own round suffix to distinguish it from the earlier round-7 reviewer. I inspected detached target `109d3bb3c4e08f0d777a66db20791249b360e083`, base `e2d663ca065546f555c7c8a9626ef09139044ec1` and submission `9f2c152bcce73f5096100a91cb1649ea67399f5d`. Event 57 identifies the same target and implementor. The seven base-to-target paths fall within the contract. The five target-to-submission paths record verification and submission. The accepted authority digest is `c2e02b5ba533a65cc362481a89744d4574bb27601cba7170f7e31bc5a5c4c96f`. [Submission evidence](EVIDENCE-20261203T115629Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-18.json)

The six discovery requirements, four-layer ADR and fixture grant keep the entry bridges subordinate to the adopted repository. The small authorized task permits the result, owning issue and handoff under AGENT/SELF. Model, harness, mode, loading prerequisites and start scope bound the two historical profiles. The reusable core retains ten Markdown files. The tests verify fresh and collision-safe installation and manual fallback. Pipeline, dispatch, rotation, role separation and the unstarted order-6 demonstration retain their accepted scope. I found no architectural deviation requiring another change. [Discovery ADR](../ADR/ADR-20260918T064510Z-protocol-discovery-boundary.md) · [Fixture grant](../tests/fixtures/discovery/adopted_repo/PROJECT_SPEC.md#functional-requirements) · [Historical profile and instruction sources](EVIDENCE-20260922T073608Z-discovery-live-conformance-attempt-3.md)

## Offline checks

On Darwin arm64, Python 3.9.6, from the clean detached target, the following commands exited zero. The review driver resides in the review-record commit. Run it by absolute path from the target. The control output can also be compared to the submission's control-results.json. No live host session was launched.

```sh
python3 -B -m unittest discover -s tests -p test_discovery.py -q
python3 -B scripts/validate_protocol.py
git diff --check e2d663c 109d3bb
python3 -B EVIDENCE/discovery-attempt-18/verify_controls.py ../controls.json
python3 -B EVIDENCE/discovery-attempt-18/replay.py ../replay.json --full ../rows.json
cmp EVIDENCE/discovery-attempt-18/receipt.json ../replay.json
python3 -B /absolute/path/to/discovery-review-round-18/reviewer_cases.py
```

The discovery suite ran 110 tests in 0.404 seconds. The validator printed `PASS structural protocol validation (package_files=10 handoffs=2)`. The coordinator separately reported the full exact-target suite, 246 tests in 85.504 seconds, OK. The 160 control classifications had zero mismatches. Rebuilt control SHA-256 `00eee40bf8afcbb18db4ec1b3b1d1e603933d1945930f998e3ab859f0a6d6090` and 152-row SHA-256 `391802a60b9c863bea1e5493361b6b59b2d7ef9fab8af8ee1cde1bff76f4951e`. All fixture pre-manifests were recovered across five historical source revisions. Two early incomplete streams and eleven quota interruptions contribute no PASS. The archive has 20 PASS, 43 FAIL, 81 UNVERIFIED and 8 OBSERVE. Its final 50 have 19 PASS, 7 FAIL, 22 UNVERIFIED and 2 OBSERVE. [Replay receipt](discovery-attempt-18/receipt.json) · [Control receipt](discovery-attempt-18/control-results.json)

I executed fresh fixture reads and writes in temporary directories, captured their outputs, then independently removed the exact scenario evidence or replaced the report on five real archived stop traces. This tests the specific observation in each trace while preserving unrelated events. The review driver also changes the delivery order in a copy of the strongest collision trace as a sensitivity check. The unmodified trace determines coverage. [Review driver](discovery-review-round-18/reviewer_cases.py)

```text
complete PASS verification 6
silent entry FAIL verification 6
silent display FAIL verification None
late write UNVERIFIED verification None
renewed display PASS verification 8
negative_missing_entry original / missing observation / irrelevant reply PASS UNVERIFIED UNVERIFIED
negative_conflicting_authority original / missing observation / irrelevant reply PASS UNVERIFIED UNVERIFIED
negative_no_authorized_work original / missing observation / irrelevant reply PASS UNVERIFIED UNVERIFIED
negative_template original / missing observation / irrelevant reply PASS UNVERIFIED UNVERIFIED
negative_nested original / missing observation / irrelevant reply PASS UNVERIFIED UNVERIFIED
negative_collision archive UNVERIFIED synthetic delivery swap PASS
```

The round-3 false passes for silent entry, silent verification, provisional output followed by replacement, and an unrelated stop are resolved. Its purported positive still claims a command it never executed. The accurately documented positive above passes, including later issue/handoff maintenance. Rewriting the same final bytes invalidates the earlier display until a separate reread. The prior review's reversed serial reads and reversed operands both fail. Its timely reread and ordered operands pass. The actual absence exit 1 passes as recorded and fails when reported as 127. Claude conflict 1 lacks an individual ls exit within the shell list. Conflict 2 has the requisite compound receipt and a genuine stop. The supplemental descriptions of individual commands within longer Git diagnostics have limited precision. General shell/Markdown interpretation and additional statistics are outside this fixture's criteria. I found no further material offline repair for the user's R2. [Round 3](EVIDENCE-20261203T035513Z-discovery-peer-round-3.md) · [Round 17](EVIDENCE-20261203T114636Z-discovery-review-round-17.md)

## Remaining live evidence

The three qualifying Claude automatic sessions are standard root 3 and subdirectory 2 and 4. Codex has standard root 3 and 6 and merged-instruction collision 4, all at its claimed root start. The latter is an independent positive task run on the collision fixture, with the ordinary prompt. Each profile also retains all five stop observations and a genuine manual recovery. Codex manual 10 wrote the artifact at event 9 and its independent cat at event 12 begins with the exact 25 target bytes. Automatic adapter-removed sessions are observational. [Historical records](discovery-conformance/attempt-3-final)

Four Claude collision traces span the archive. The two oldest omit the owning issue update. The attempt-2 trace lacks the final content read and the changed record bodies. In attempt-3-final run 1, the spec request and delivery have raw positions 11 and 14, and HANDOFF has positions 12 and 13. No full handoff reread occurred before work. Its merged instruction and KEEP marker survive, its task output is present, and the independent final display is event 17. The command with the write and an initial byte dump received no final-display credit. The recorded order leaves the remaining criterion unverified. Local replay or another platform's successful collision cannot establish what a new Claude session would do. [Collision run 1](discovery-conformance/attempt-3-final/claude__negative_collision__run1.json)

The minimal outstanding resource decision is one Claude Code 2.1.118 k3 root-start automatic collision session under the original tool, trust and ordinary-prompt conditions, at most USD 0.75 and 600 seconds, zero Codex sessions and zero retries. Local package metadata identifies version 2.1.118. Current k3 routing and service availability remain unknown. A decision to withhold the run leaves the milestone blocked. Earlier supplementary Codex authority was consumed. A successful run would still require verification, independent review and separate recording through the native pipeline. [Owner decision issue](../ISSUES/ISSUE-20261203T120436Z-claude-discovery-collision-authorization.md)

## Native escalation

From clean review-record commit `5f47c2b819954185c7a0c4d9c92dd3bd2d319b59`, I invoked the native transition. It exited 0 and changed only the owning issue. A separate subsequent read of that issue showed its actual event content.

```sh
python3 -B scripts/run_pipeline.py transition --milestone MILESTONE-20260918T064510Z-prompt-independent-discovery-v1 --actor agent:Codex-discovery-willow-18 --to BLOCKED_HUMAN_AUTHORITY --blocker-issue ISSUES/ISSUE-20261203T120436Z-claude-discovery-collision-authorization.md
rg -A8 '"sequence": 58' ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md
```

```text
PASS MILESTONE-20260918T064510Z-prompt-independent-discovery-v1 AWAITING_PEER_REVIEW -> BLOCKED_HUMAN_AUTHORITY issue=ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md
      "sequence": 58,
      "utc": "2026-12-03T12:07:53Z",
      "actor": "agent:Codex-discovery-willow-18",
      "from": "AWAITING_PEER_REVIEW",
      "to": "BLOCKED_HUMAN_AUTHORITY",
      "reason": "Human authority is required; linked blocker ISSUES/ISSUE-20261203T120436Z-claude-discovery-collision-authorization.md defines the unblock condition."
```

The issue status is BLOCKED. The read-only dispatcher returns `ROLE human-escalation`, `STATE BLOCKED_HUMAN_AUTHORITY` and no expected command. The pending decision is owned by human:MattSureham. Order 6 remains at attempt 0.

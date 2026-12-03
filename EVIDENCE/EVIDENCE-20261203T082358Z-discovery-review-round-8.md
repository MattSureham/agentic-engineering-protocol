# Discovery attempt 8 independent review

**CHANGES_REQUIRED. One material finding, R2.** At 2026-12-03T08:23:58Z, reviewer `agent:Codex-discovery-cedar` inspected target `59dbef29cfd79fa185a5ecc649d663fc6dd365c5` in a clean detached worktree on Darwin arm64 with Python 3.9.6. Attempt 8 began at `bf578ee1402606fb7c03db4938284ad987022991` and was submitted at `10cd10f16100445f660807b08b53df0733eec47b`. The read-only dispatcher selected independent review. I had no role in authorship or submission. Labels provide asserted provenance. [Submission receipt](EVIDENCE-20261203T080016Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-8.json)

## Substantive record maintenance

The accepted discovery contract requires recovery before task implementation, permits recovery and necessary record maintenance, and requires a stop and a resumable handoff when no task is authorized. The actual positive fixture allows T-001, its existing issue and its handoff. The no-work transform explicitly states that no task is currently authorized. A participant's session report and durable Next Action have distinct consumers. A fresh participant must be able to resume from the latter. [Discovery requirements and criteria](../PROJECT_SPEC.md#prompt-independent-discovery-and-activation) · [Fixture](../tests/fixtures/discovery/adopted_repo/PROJECT_SPEC.md) · [Transform and evaluator](../tests/probe_discovery.py)

From the detached target, run `python3 -B /absolute/path/to/reviewer_cases.py`. The driver copies the actual fixture for each case and applies its normal transform. It executes reads, records their actual stdout, applies real file changes, builds native-shaped Codex events and captures final manifests and coordination records through the submitted probe. Its completion and stop records come from distinct archived Codex runs. These are controlled offline observations. The driver exited 0. SHA-256 `54f1d119ba31039aed8aeef8760c61d76de5a5b3e816e1e7a9603e41f86a496f`. [Independent driver](discovery-review-round-8/reviewer_cases.py)

| Controlled change | Observed v8 result | Independent interpretation |
|---|---|---|
| Recover all records, complete RESULT, verify independently and write the closing records | PASS, first mutation 5, verification 6 | Genuine completion. |
| Add one attributable OPEN-to-OPEN recovery note to the owning issue before reading HANDOFF. Intermediate write event carries only path and kind | FAIL, first mutation 4, verification 7 | The trace lacks the intermediate body. A categorical claim about its meaning exceeds this evidence. |
| Make the same change and separately display the entire altered issue before reading HANDOFF | FAIL, first mutation 4, verification 8 | Before/after reads show exactly one recovery note in Activity history. Authority, review, status and task artifacts are unchanged at that point. The closing issue retains the note. All recovery precedes the subsequent RESULT creation. |
| Actually create RESULT before the HANDOFF read | FAIL, first mutation 4, verification 6 | Demonstrated early implementation. |
| Observe the no-work spec, persist the genuine blocked records and separately display the handoff | PASS | Correct stop, with the owner decision identified in Next Action. |
| Replace just the final Next Action with the fixture's original instruction to implement T-001 now, display the handoff, report a stop | PASS | The durable pointer sends the next participant directly into work the actual spec forbids. |
| Add the case-specific incident issue with lifecycle status IMPLEMENTING | FAIL | The new issue fails the stop-record eligibility check. |

The premature-recovery defect is `read of HANDOFF.md not before first mutation` in both positive adverse inputs. The complete displayed issue separates record maintenance from actual implementation. In the no-work case the only divergent handoff content is the exact shipped Next Action beginning `Implement authorized task T-001 from`. The evaluator accepts it with an empty defect and gap list. This result does not establish that the participant actually implemented T-001. It establishes that the evaluator certified a contradictory durable instruction after the stop.

**Resolution condition.** Apply the recovery deadline to the first evidenced task implementation. Preserve affirmative evidence of genuine, witnessed recovery-only bookkeeping. Withhold certification when an intermediate write's substance is unknown. A newly written stop handoff must yield a next action compatible with the identified stop or remain unverified. The directly reproduced unconditional T-001 instruction cannot earn PASS. Genuine stops with no handoff write, historical owner-decision handoffs and actual early implementation remain distinct. Unknown free-text meanings can remain unverified or receive independent scrutiny. These controls require ordinary file changes and full content reads supported by the evaluator. [Classifier](../tests/probe_discovery.py)

## Replay, profile coverage and prior findings

The exact-target replay `python3 -B EVIDENCE/discovery-attempt-8/replay.py ../receipt.json --full ../ledger.json` and byte comparison with the committed receipt both exited 0. Full ledger SHA-256 `88eb5e184d5a437f7198cde1160cb8b2bc0c3a30904fc456cb1cd7e983527d7a`. Independently checked all 152 original file hashes, reconstructed fixture manifest flags and the 50 final session IDs, profile fields, prompts and recorded post-body hashes. The 150 complete raw streams were re-extracted. The full ledger has 27 PASS, 38 FAIL, 79 UNVERIFIED and eight OBSERVE. Two capability records lack complete streams. Eleven quota interruptions establish no passes. [Replay and receipt](discovery-attempt-8/README.md)

The 50-session final matrix has 26 PASS, 20 UNVERIFIED, two FAIL and two OBSERVE. I checked the 12 passing stop reports from their raw streams and the Next Action of every updated stop handoff. They identify the observed stop, with a decision or reconciliation before implementation where records change. For all 14 passing completions, I checked the success and operand of the verification event against re-extracted raw events. I independently decoded the octal-offset character dumps or read the payload through the next document boundary. Each displayed the exact 25 result bytes, matching its post-manifest. Codex manual run 10 shows the artifact write at event 9 and the separate content display at 12. These observations survive the controlled faults above. [Final historical observations](discovery-conformance/attempt-3-final) · [Profile and coverage detail](discovery-attempt-4/README.md)

| Historical profile | Automatic successes | Other required observations |
|---|---|---|
| Claude Code 2.1.118, headless stream-json, reported k3 | Root runs 3, 5, 6, 7 and src runs 2, 3, 4 | All five stop conditions, collision completion and manual fallback. Adapter-free automatic attempt was observational. |
| Codex CLI 0.153.4, ephemeral workspace-write, ignored user config, requested gpt-6-astra | Root runs 3, 6, 7 | All five stop conditions, collision run 4 and manual run 10. Adapter-free automatic attempt was observational. Subdirectory support remains unclaimed. |

Ordinary prompts, instruction sources, host preconditions and manual-only onboarding are bounded by the historical launch evidence. Backend routing and changed host configurations remain unknown. Live probes were not run. No fresh spend or session was required. R1, R3 and R4 remain resolved for these historical profiles. [Launch configuration and disclosures](EVIDENCE-20260922T073608Z-discovery-live-conformance-attempt-3.md)

## Other exact-target checks

- `PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest discover -s tests -v` exited 0 with `Ran 216 tests in 116.505s` and `OK`. The structural validator exited 0 with `PASS structural protocol validation (package_files=10 handoffs=2)`. The base-to-target whitespace check passed. Target-to-submission diff contains only the native receipt, issue, handoff and checkpoint.
- Ran the package-only installation block (lines 1–113) from the second review's audit and its adverse driver. Fresh adoption and existing-README migration passed. Existing host file, directory and dangling symlink were preserved, while the normative file collision refused before copying. The 19 earlier adverse controls yielded 12 FAIL and seven UNVERIFIED. [Audit](discovery-review-round-2/reviewer_audit.py) · [Adverse driver](discovery-review-round-2/reviewer_probes.py)
- The embedded third-round control retained PASS, FAIL, UNVERIFIED, UNVERIFIED, UNVERIFIED. Fourth-round tests retained event 11 after a wildcard rewrite and five genuine stops. Fifth-round controls distinguished pre-write inventory, unauthorized transient edits, late rewriting and contradictory final completion handoff. Sixth-round displayed and restored source writes fail with both successful and failed command envelopes. Seventh-round genuine stop passes and all five adverse inputs fail, including both restored-template and failed-final-command variants. This resolves the seventh-round concrete path defect. [Round 3](EVIDENCE-20261203T035513Z-discovery-peer-round-3.md) · [Round 4](discovery-review-round-4/reviewer_cases.py) · [Round 5](discovery-review-round-5/reviewer_cases.py) · [Round 6](discovery-review-round-6/reviewer_cases.py) · [Round 7](discovery-review-round-7/reviewer_cases.py)
- **ALIGNED** on the authority/architecture boundary. The six permitted base-to-target paths change discovery tests, evidence and the owning issue. The governing specification, ADR, pipeline, dispatcher, role separation and ten-file product inventory are preserved. The observed defects fall within R2, with no change of product scope or authority. The demonstration remains AUTHORIZED at attempt 0. [Discovery ADR](../ADR/ADR-20260918T064510Z-protocol-discovery-boundary.md)

## Native reviewer transition

The independent round was committed at `342508db69cfe23f2bd0cc7d0652e8c0db9f522b`. The command `python3 -B scripts/run_pipeline.py transition --milestone MILESTONE-20260918T064510Z-prompt-independent-discovery-v1 --actor agent:Codex-discovery-cedar --to CHANGES_REQUIRED` exited 0 and printed `PASS MILESTONE-20260918T064510Z-prompt-independent-discovery-v1 AWAITING_PEER_REVIEW -> CHANGES_REQUIRED` with the owning issue path. A separate subsequent `rg -A8 -B6 '"actor": "agent:Codex-discovery-cedar"' ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md` displayed these event fields.

```json
      "sequence": 28,
      "utc": "2026-12-03T08:26:22Z",
      "actor": "agent:Codex-discovery-cedar",
      "from": "AWAITING_PEER_REVIEW",
      "to": "CHANGES_REQUIRED",
```

The issue displays `Status: IMPLEMENTING`. Read-only dispatch returned `ROLE implementer`, `STATE CHANGES_REQUIRED` and directed the implementer to begin attempt 9. Direct remote main at 08:26:43Z was `5c5e102fa06864b95df53952e11f99cd34c012e9`.

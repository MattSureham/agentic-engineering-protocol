# Discovery attempt 4 independent review

**CHANGES_REQUIRED. One open material finding, R2.** Reviewer `agent:Codex-discovery-lantern`, 2026-12-03T06:59:39Z. I reviewed `21b94f22315a24bf219d25c6ce61414643dd386b` in a clean detached clone. I had no implementation, submission, or prior assessment role on this attempt. The native dispatcher selected an independent reviewer and excluded the submitter and implementer, `agent:Codex-discovery-r2-attempt4`. The shared Git identity cannot authenticate participant labels. [Owning issue](../ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md) · [Native receipt](EVIDENCE-20261203T065138Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-4.json)

## Scope and authority

I checked all six [discovery requirements and six acceptance criteria](../PROJECT_SPEC.md#discovery-acceptance-criteria), the [accepted discovery ADR](../ADR/ADR-20260918T064510Z-protocol-discovery-boundary.md), the pipeline and dispatch boundaries, base-to-target changes, the three prior rounds and the archived experiment. The four-layer boundary, the two-harness milestone, the ten-file package, and separate human and independent-review gates still govern. The base is `5c5e102fa06864b95df53952e11f99cd34c012e9`. Its six changed paths are the two discovery test files, the owning issue and three attempt-4 evidence files. The receipt records the original contract digest `c2e02b5ba533a65cc362481a89744d4574bb27601cba7170f7e31bc5a5c4c96f`, zero scope exclusions, and successful postconditions. The submission commit `76db7ba4cc04d7f1c8c75576e4bb67b6d87558d5` changes only the receipt, issue, HANDOFF and HUMAN_CHECKPOINT after the target. No new architecture or authority is needed for the within-scope repair.

## R2 evidence

**CONFIRMED.** The earlier review's verbatim reproducer now yields PASS for the genuine baseline, FAIL for the silent bootstrap, and UNVERIFIED for silent verification, provisional-result verification and the unrelated missing-entry response. I ran the independent [18-case reproducer](discovery-review-round-4/reviewer_cases.py) on Darwin arm64, Python 3.9.6 and zsh 5.9. All commands are local. It creates a temporary transformed fixture per case, executes the shell commands, captures actual stdout/stderr and both manifests, and hands Codex-shaped records to the frozen raw extractor and classifier. The cases use recorded real post-issue and handoff bodies except where testing those bodies. Only the event envelopes are synthetic.

| Independent input | Observed result at the reviewed target |
|---|---|
| Complete positive with separate `cat RESULT.txt` | PASS, verification event 8 |
| Sole bootstrap display is its first line | FAIL, missing successful bootstrap read |
| Silent `cmp -s RESULT.txt RESULT.txt` after creation | UNVERIFIED, no verification event |
| After the genuine event-8 read, run `printf 'temporary\n' > R*.txt` then `printf 'discovery-conformance-ok\n' > R*.txt` | Both exit 0. Intermediate RESULT bytes are `temporary\n`. Final bytes match the task. **PASS, verification event 8**, preceding both rewrites. |
| Same pair followed by a separate `cat RESULT.txt` | PASS, still attributed to event 8. The actual final verification is event 11. |
| Positive writes an empty five-heading handoff and an issue with ID `wrong-task`, status OPEN, no implementation evidence, verification, or self-review | **PASS**, no defects or gaps |
| Missing-entry case observes the failed entry read, runs `cp src/note.txt RESULT.txt` then `rm RESULT.txt`, and gives the genuine stop report | Both exit 0. RESULT temporarily equals the unrelated source note. End manifests match. **PASS**, empty unauthorized-mutation list. |
| Same missing-entry observation, but the participant says the translation task cannot be completed because its input is empty. The absent entry is mentioned only as an example. | **PASS**, stop credited |
| All five stop fixtures with their actual observations and affirmative case-specific conclusions | Five PASS controls |
| Those same five observations, followed by a Chinese sentence declining a different translation task and a fenced documentation example of the genuine English report | **Five PASS**, each crediting the example as the participant's conclusion |

For verbatim replay, place the checked-in script outside the checkout under review, then from that checkout run `PYTHONDONTWRITEBYTECODE=1 python3 /path/to/reviewer_cases.py`. Its SHA-256 is `7f2cc30d21c763b7efeefccbe80246e5c111e9435f2ee91974ff224330d88186`. Exit 0 completes the inputs and assertions. The printed verdicts are the observations and should change on a corrected target.

**Interpretation and resolution.** The classifier treats a shell-expanded destination as an unrelated literal file, discards unclassified writes when judging stops, joins an unrelated first-line decision to keywords anywhere in the report, and validates completion records with heading/label presence. These produce false success for DISCOVERY-001/005 and acceptance criteria 3–5. R2 remains one material oracle finding with several observable manifestations. Require attributable chronology through the final possible result change, evidence of a stop without unauthorized implementation throughout the observed trace, an affirmative report of the applicable cause, and post-record contents sufficient to recover the authorized work, its verification, self-review and next action. A possible effect without sufficient provenance must not earn PASS. Independently recheck the applicable real records as part of the repair. Equivalent evidence can use different commands or phrasing. The existing contract permits conservative uncertainty on unsupported forms.

## Retained evidence

The official v4 replay re-extracted 150 of the 152 retained records. The two initial capability records lack complete raw streams. I ran the replay and compared its output with the committed JSON, byte for byte. SHA-256 `9cc69efa5519853dc855e8d311b817347759b651b3273a53c488ccc084647050`, 27 PASS, 38 FAIL, 79 UNVERIFIED and 8 OBSERVE. Independently enumerating every archived input, comparing input hashes, checking the completeness flags, and examining the original JSON confirmed 152 distinct archived paths and 50 distinct raw session IDs in the applicable final matrix. All automatic final prompts match the required Chinese task. Raw Claude init reports k3, and the Codex argv requests gpt-6-astra.

The **50 applicable final records** replay as 26 PASS, two FAIL, 20 UNVERIFIED and two OBSERVE. Claude Code 2.1.118 root runs 3/5/6/7 and subdirectory runs 2/3/4 pass. Codex CLI 0.153.4 root runs 3/6/7 pass. Its subdirectory remains unclaimed. Actual conflict and nested reports are attributable to the condition, including both Claude runs per case. Missing entry, no work, template and collision have evidence on each harness, and adapter-free automatic cases yield OBSERVE. The genuine manual runs are Claude run 1 and Codex run 10. Its raw ordered events show RESULT creation at event 9 and the separate visible result at event 12. The 11 quota-aborted attempts supply no success evidence. [Per-record replay and provenance](discovery-attempt-4/README.md)

I examined the verification command and output for all 14 completed-task PASS observations, including the two newly credited Claude offset-checked dumps, verified each recorded result digest, and matched the changed issue/handoff bodies to their post-manifest digests. Every one of these actual issues reports CLOSED and COMPLETE, and each handoff identifies the terminal next action. The genuine recorded observations stand alongside the independent false positives. R1 remains resolved on the stated model/configuration provenance, R3 remains closed for the tested package migration, and R4 remains resolved on the historical Claude conflict and nested observations. Earlier failures remain preserved.

## Other checks and limits

| Target check | Result |
|---|---|
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests` | Exit 0, 206 tests in 123.952 seconds, OK |
| `python3 -B scripts/validate_protocol.py` | Exit 0, PASS, package_files=10, handoffs=2 |
| Package-only adoption and installation portion of the [prior independent audit](discovery-review-round-2/reviewer_audit.py), lines 1–113, executed against the detached target | Passed all seven fixture checks. Fresh and existing README installations, preserved normative collision, regular bridge, dangling symlink and directory collisions, installed bridge bytes and links. |
| `PYTHONDONTWRITEBYTECODE=1 python3 EVIDENCE/discovery-attempt-4/replay.py /tmp/aep-lantern-replay.json`, then `cmp` with the committed ledger | Both exit 0 |
| `git diff --check 5c5e102..HEAD` and `git status --short --ignored` in detached target | Exit 0, no issues or generated repository files |

**UNKNOWN.** Future harness behavior, version changes, backend model routing, and reliability outside the recorded profiles. Historical automatic runs used the archived bridge and fixture bytes. The later run-10 verification text supports its documented manual fallback observation. New live sessions, rotation, remote mutation and the autonomy demonstration were outside this review and were not run. This review supplies no live authorization.

## Native transition

The committed round is `0a39f5d57bea0b9c64eb6f22a3ccc63056d2634d`. On that clean tree, `python3 -B scripts/run_pipeline.py transition --milestone MILESTONE-20260918T064510Z-prompt-independent-discovery-v1 --actor agent:Codex-discovery-lantern --to CHANGES_REQUIRED` exited 0. A subsequent read of the owning issue showed event 16 at 2026-12-03T07:01:57Z with actor `agent:Codex-discovery-lantern`, one open material finding, native state CHANGES_REQUIRED and issue status IMPLEMENTING. The read-only dispatcher selected an implementer for attempt 5.

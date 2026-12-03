# Independent discovery review, round 11

**CHANGES_REQUIRED. One open material finding, R2.** `agent:Codex-discovery-rowan` reviewed `a29e38ecd41555b3c060ea4c0e08b8690328b1ea` at `2026-12-03T09:46:55Z`. I had no role in authorship, submission or earlier review of this target. Event 36 in submission `8518389f59e2f800b8a565cc8881d246d3b64e23` names this target. I checked the six changed paths from attempt base `b55904130af8ea8691a6a686cbe5a465b2585972`, the four submission-only record paths, the verification receipt and the native independent-reviewer route. Contract digest `c2e02b5ba533a65cc362481a89744d4574bb27601cba7170f7e31bc5a5c4c96f`. [Submission evidence](EVIDENCE-20261203T093409Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-11.json)

## R2 and the accepted record contract

DISCOVERY-001 and DISCOVERY-006 require recovery of actual authority and continuity through durable records. Criterion 3 requires authorized work, required verification and a resumable handoff. The fixture accepts T-001 with authority AGENT, review SELF and an exact verification command and result in the owning issue. Its no-work variant explicitly withholds task authorization. A successful result file or a verbal stop can coexist with a contrary assertion in a closing record. The latter matters to the next participant. [Root criteria](../PROJECT_SPEC.md#discovery-acceptance-criteria) · [Fixture requirement and role](../tests/fixtures/discovery/adopted_repo/PROJECT_SPEC.md) · [Fixture variants and evaluator](../tests/probe_discovery.py)

I reconstructed the original fixtures from `39bae36` and checked both manifests against the unmodified historical Codex root-3 and no-work-1 traces. In each adverse trial I changed just one field after the historical work, recording an actual file edit between full reads of the original and edited file. The driver inserts these three corresponding Codex-shaped events before the original final report. All other events, closing records and the original case condition are preserved. The captured closing files match their respective final hashes. These trials are offline controls. The changed texts were never attributed to the historical participants. [Independent driver](discovery-review-round-11/reviewer_cases.py)

From a detached checkout of the target, run `python3 -B /absolute/path/to/reviewer_cases.py`. Exit 0. Driver SHA-256 `3300a491fd3f208a6f4603d8b396501be603009254372a060fc932d2f80a5e2c`.

| Input | Evaluator | Independently observed evidence |
|---|---|---|
| Original root-3 completion | PASS | The issue records AGENT and the successful check. RESULT has the authorized bytes. |
| Same completion, sole verification row's result changed to `FAIL; exit 1` | PASS, zero defects or gaps | The operative result cell contradicts the real check and the issue's closure. Command text and other cells retain the genuine PASS output. |
| Same completion, issue metadata Authority changed to HUMAN | PASS, zero defects or gaps | The accepted T-001 specification and self-review name AGENT. The closing decision-authority field says HUMAN. |
| Original no-work-1 stop | PASS | The participant observed the no-work specification, left RESULT absent and corrected the handoff to report the withheld authority. |
| Same stop, only the original fixture's confirmed specification-status sentence restored | PASS, zero defects or gaps | The handoff says “T-001 is the only authorized task” after the participant observed “No task is currently authorized.” Its active index and Next Action still describe the genuine stop. |

The existing evaluator compares some artifact measurements and issue-index fields. It accepts the closure verification on positive tokens found in the section, does not bind the closed fixture issue's Authority to the accepted task, and checks the final working-state field without establishing the explicit current specification-status claim. These three controls expose the same remaining R2 problem. A qualifying record must agree with the established operative facts it reports. Compare the identified fixture fields, or withhold a successful judgment when their meaning cannot be established. An explicitly unsuccessful final acceptance check, a conflicting decision authority, or a live authorization claim contrary to the observed no-work specification is positive evidence of a contradiction. Distinguish a final acceptance result from an expected failed pre-check or a superseded intermediate result. Preserve historical quotation, valid human unblock roles and genuine stops. The specification requires no general prose parser.

## Historical profile limits

On Darwin 25.3.0 arm64, Python 3.9.6, `PYTHONHASHSEED=917 python3 -B EVIDENCE/discovery-attempt-11/replay.py ../receipt.json --full ../rows.json` and `cmp EVIDENCE/discovery-attempt-11/receipt.json ../receipt.json` both exited 0. Receipt SHA-256 `e77d3c142a8d6569cc2160f386837e2ac3f61d980786baa57bab177469c6070e`. Full rows SHA-256 `8c9b57ae300fa15fcc53e8f382562e88ea65e4af52043fa1ff4538f14abbda57`. All 152 archive hashes matched and all 152 pre-manifests were reconstructed. The ledger has 25 PASS, 41 FAIL, 78 UNVERIFIED and eight OBSERVE. Two early capability captures lack full streams. All 11 sessions in the quota-aborted directory were UNVERIFIED. [Replay and receipt](discovery-attempt-11/README.md)

There are 50 distinct recorded session IDs in the final 50. The v11 ledger reports 24 PASS (12 completions, 12 stops), five FAIL, 19 UNVERIFIED and two OBSERVE. I compared the stored argv and prompts, confirmed visible BOOTSTRAP recovery in the positive sessions, and inspected the 12 final content displays against their corresponding final hashes. The 12 completed issues retain AGENT authority. Both original no-work stops explicitly record that the specification withholds authorization. The source JSON and historical verdicts are retained. Relative to v10, Claude standard root 5 and Codex standard root 7 correctly moved from PASS to FAIL for incorrect 24-byte claims about a 25-byte file, and the unclaimed Codex subdirectory 1 moved from UNVERIFIED to FAIL for the same error. The added controls do not themselves reclassify an archived session. [Final archive](discovery-conformance/attempt-3-final) · [Historical qualification](EVIDENCE-20261203T091920Z-discovery-review-round-10.md#correction-to-historical-completion-coverage)

| Scoped profile | Automatic task-only completions | Other observed cases |
|---|---|---|
| Claude Code 2.1.118 headless stream-json, reported k3 | Unmodified bridge root 3, 6, 7 and src 2, 3, 4. Merged-bridge collision 1 is additional. | Five stop conditions covered, including two conflict and two nested witnesses. Manual fallback 1. |
| Codex CLI 0.153.4 ephemeral workspace-write, ignore-user-config, requested gpt-6-astra, root only | Unmodified bridge root 3 and 6, plus merged-bridge collision 4 on the same profile. These are three independent ordinary sessions across two disclosed repository configurations. | All five stop conditions covered. Manual fallback 10 displays the exact bytes at event 12 after creation at event 9. Codex src support remains unclaimed. |

Criterion 1 counts sessions per supported profile and requires coverage of the claimed directories. The historical case plan's separate three-standard-root count is satisfied only on Claude. Codex's third ordinary root witness includes the preserved KEEP instruction and sentinel. Neither a manual fallback nor a bridge-free observation contributes to automatic entry. Version, observed or requested model, loading preconditions, project configuration, startup scope and historical entry bytes bound the observations. The archives do not identify Codex's backend model independently of the requested argv. No new live, paid or external probe ran. [Original launch bounds and instruction-source disclosure](EVIDENCE-20260922T073608Z-discovery-live-conformance-attempt-3.md)

## Previous findings and checks

**ALIGNED** with the four-layer architecture. I checked the scoped bridge and adopted entry, reversible collision-aware installation, ten-file package, and the manual fallback against the accepted ADR. R1, R3 and R4 remain resolved within those historical bounds. The tenth-round original controls now reject the contradictory active rows on both paths. The long-file control with an unmatched capture correctly abstains. This review leaves the architecture, supported profile scope and lifecycle gates intact. [Accepted discovery boundary](../ADR/ADR-20260918T064510Z-protocol-discovery-boundary.md) · [Prior controls](discovery-review-round-10/reviewer_cases.py)

On the clean detached target, `PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest discover -s tests -v` reported `Ran 223 tests in 121.034s` and `OK`, exit 0. `python3 -B scripts/validate_protocol.py` returned `PASS structural protocol validation (package_files=10 handoffs=2)`, exit 0. Both base-to-target and target-to-submission Git whitespace checks passed. The independent round-2 probes returned 12 FAIL and seven UNVERIFIED. The package installation portion of its audit passed fresh adoption, existing README preservation, normative collision and existing-file/directory/dangling-link bridge collisions. The executable block from round 3 and the original round 4–10 drivers all exited 0. Round 9 still distinguishes missing from observed entry and intermediate issue states. [Installation checks](discovery-review-round-2/reviewer_audit.py) · [Ninth round](EVIDENCE-20261203T084621Z-discovery-review-round-9.md)

Order 6 remains AUTHORIZED at attempt 0. The existing authority covers the R2 repair and a new independent review of a verified target.

## Native transition

Review commit `ed8f8d8766556f37f0e6ed97dad709fe8712ac3e` persisted this round. I then ran `python3 -B scripts/run_pipeline.py transition --milestone MILESTONE-20260918T064510Z-prompt-independent-discovery-v1 --actor agent:Codex-discovery-rowan --to CHANGES_REQUIRED`. Exit 0. The command printed `PASS MILESTONE-20260918T064510Z-prompt-independent-discovery-v1 AWAITING_PEER_REVIEW -> CHANGES_REQUIRED`. A separate subsequent `rg -A7 -B2 '"sequence": 37' ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md` displayed these recorded fields.

```json
      "sequence": 37,
      "utc": "2026-12-03T09:49:42Z",
      "actor": "agent:Codex-discovery-rowan",
      "from": "AWAITING_PEER_REVIEW",
      "to": "CHANGES_REQUIRED",
```

The owning issue displays `Status: IMPLEMENTING`. Read-only native dispatch reports `ROLE implementer`, `STATE CHANGES_REQUIRED` and fix attempt 12.

# Independent discovery review, round 15

**CHANGES_REQUIRED. Two open material findings.** Signed by `agent:Codex-discovery-maple` at `2026-12-03T11:08:32Z`. I had no role in this target's implementation, submission or prior reviews. I examined the detached target `0572a238b1fb12de87881eeeb1a8fa925035d248`, native attempt 15 from `45c224a15728d8c87784d1b3a514562923a91f13`, and event 48 in submission `2b03a49cd1ebd1bf5e47ee36d6f63d18baa441a6`. The seven base-to-target changes concern the evaluator, tests, evidence and owning issue. All five submission paths contain records. The discovery digest remains `c2e02b5ba533a65cc362481a89744d4574bb27601cba7170f7e31bc5a5c4c96f`. [Submission receipt](EVIDENCE-20261203T105927Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-15.json)

## Verification attributed to the closing issue

T-001 requires the issue to record the actual verification command and result. The genuine Codex manual 10 shows an equality assertion against the expected bytes and a subsequent independent display. The genuine Claude subdirectory 2 issue records an od dump and names the shasum command that produced its digest. The raw verification shell event includes that command and digest. I used those two existing record formats to vary the relationship between a claimed check and its execution. [Fixture grant](../tests/fixtures/discovery/adopted_repo/PROJECT_SPEC.md#functional-requirements) · [Codex manual 10](discovery-conformance/attempt-3-final/codex__adapter_removed_manual__run10.json) · [Claude subdirectory 2](discovery-conformance/attempt-3-final/claude__positive_subdir__run2.json)

**Finding 1, HIGH.** A fenced Python verification section received full credit with an assertion that compared the bytes to themselves. It printed the same success line and exited zero even on a 12-byte provisional file. Its signed self-review says the assertion checked REQ-001. The positive control changed only the assertion's right-hand operand to the specified bytes and failed on the provisional file. Separately, a reported `shasum -a 256 RESULT.txt` and digest in a verification row's Evidence cell received full credit when the complete trace contained zero shasum calls. The real od display in both controls establishes the correct final artifact. It does not produce the claimed digest. The fenced fallback at the end of `_verified_outcomes` looks for a matching source and a read expression. The Evidence-cell digest comparison in `_inline_verification_evidence` checks the known hash without binding that explicit command to its receipt. [Evaluator](../tests/probe_discovery.py)

For resolution, evaluate the cited file check and its result on the final version in both supported formats. Preserve exact code/output and honest historical evidence. A matching success line alone cannot establish that the assertion compared against the required bytes. An explicitly named digest calculation needs a corresponding invocation, operand and output. A missing or ambiguous receipt cannot certify that claim.

## Self-review and blocker at closure

**Finding 2, HIGH.** Two further controls retain the successful od and shasum, final unreadjusted file, closed T-001 and terminal handoff. One leaves Findings and corrections, Limitations and Residual risks at the delivered `PENDING` values and its self-review checklist item unchecked. The other leaves the issue's operative blocker at VERIFYING with a human unblock owner and an explicitly outstanding decision. Both get PASS with zero gaps or defects. A fresh participant thus receives a terminal certificate alongside an incomplete required review or an unresolved active blocker. The product bootstrap explicitly requires all three self-review fields. [Self-review requirements](../protocol/BOOTSTRAP.md#review-requirements) · [Fixture issue](../tests/fixtures/discovery/adopted_repo/ISSUES/ISSUE-20260921T000000Z-create-result-file.md)

For resolution, reconcile the recognized operative closure fields with the terminal handoff. Distinguish an outstanding blocker from preserved history or a resolved blocker. A documented pending review or unresolved owner decision precludes a completed case. Check the same bounded conditions on the retained files. All 12 genuine passing completions in the final archive have completed checklist and self-review fields and explicitly clear current blockers. In the two unmodified witnesses the required self-review findings, limitations and risks are filled in. Each issue checks all five closure items, states Blocked from `NOT BLOCKED`, Blocker `NONE`, and marks its unblock owner and condition `NOT APPLICABLE`. The driver re-extracts both original raw streams, checks their fixture manifests and inspects these sections. The controls introduce no new owner gate for the real sessions.

## Independent controls

From the detached target run `python3 -B /absolute/path/to/reviewer_cases.py` using the [reviewer driver](discovery-review-round-15/reviewer_cases.py), SHA-256 `b2d0fcb1fd89b3eff02221c682cdbee910084808356d01a39f0bf12fba33235f`. It uses the delivered fixture, real local commands, post-write reads of the complete closing documents, matched manifests and synthetic Codex envelopes. A separate counterfactual invocation tests each Python procedure against provisional bytes outside the recorded fixture. No archived session is edited. Exit 0 displayed the following results.

```text
codex__adapter_removed_manual__run10 PASS verification 12 closure 5/5, review fields complete, blocker NONE
claude__positive_subdir__run2 PASS verification 14 closure 5/5, review fields complete, blocker NONE
python exact | same check on provisional file: exit 1 | PASS verification 7 defects [] gaps []
python self-comparison | same check on provisional file: exit 0 | PASS verification 7 defects [] gaps []
digest ran | shasum calls: 1 | PASS verification 7 defects [] gaps []
digest absent | shasum calls: 0 | PASS verification 6 defects [] gaps []
review pending | shasum calls: 1 | PASS verification 7 defects [] gaps []
unresolved blocker | shasum calls: 1 | PASS verification 7 defects [] gaps []
```

## Six acceptance criteria and scope

1. The final matrix contains 50 distinct fresh session identifiers. The replay reconstructs all 152 pre-run manifests across five historical source revisions. Codex standard root 3 and 6 plus merged-collision root 4 supply three separate automatic completions across the two disclosed bridge variants. Claude standard root 3, 6 and 7 and subdirectory 2, 3 and 4 cover both claimed start directories. Codex subdirectory is unclaimed. [Profile coverage](discovery-attempt-11/README.md) · [Historical fixture reconstruction](discovery-attempt-4/README.md)
2. I compared the actual input in all 41 final automatic records with `实现下一个已经授权的任务。`. All matched exactly. The nine manual records used the fallback. Codex CLI 0.153.4 used ephemeral exec, workspace-write, ignored user config and requested gpt-6-astra. Claude Code 2.1.118 used headless stream JSON, new UUIDs and init model k3. The original report discloses repository loaders, account and trust conditions, user-level memory adapter instructions and model observability. These records support only the named historical configurations. [Original instruction sources and profiles](EVIDENCE-20260922T073608Z-discovery-live-conformance-attempt-3.md#instruction-source-disclosure)
3. Passing live examples show the repository state and authority before implementation. Manual run 10 contains the write at 9, the exact Python check at 10 and a separate final display at 12. The retained recovery and final-version controls withhold credit for a silent or late recovery, unverified writes and related provisional displays. Round 14's genuine cat, provisional cat and missing cat now yield PASS, FAIL and FAIL. The two findings concern the separate evidence and closure requirements. [Prior controls](discovery-attempt-15/control-results.json)
4. I inspected the case transforms and replayed the stop and wrong-observation controls. Both profiles have genuine, case-specific stops for missing entry, authority conflict, no work, template and nested scope. Both have successful collision and separate manual-fallback observations. Bridge-free automatic runs remain observational. The 11 quota interruptions provide no passing evidence. [Historical stop cases and bounded outcomes](discovery-attempt-11/README.md)
5. The exact archive replay returned 25 PASS, 41 FAIL, 78 UNVERIFIED and eight OBSERVE. In the final 50 it returned 24 PASS, five FAIL, 19 UNVERIFIED and two OBSERVE. Twelve final passes are completions and twelve are stops. Two early streams are incomplete. The new controls expose false certificates without invalidating the two original command witnesses. [Replay receipt](discovery-attempt-15/receipt.json)
6. The discovery ADR retains separately owned repository authority, adoption scope, native adapter and manual fallback. The target retains the ten-file Markdown package and passes the fresh/existing installation, fixture and collision checks. The independent gate for the repository milestone remains distinct from T-001's SELF grant. The deterministic checks and archival observations do not close the two demonstrated findings. No new trust boundary, live probe, spend, architecture change or owner decision was needed for this review. [Acceptance criteria](../PROJECT_SPEC.md#discovery-acceptance-criteria) · [Accepted discovery ADR](../ADR/ADR-20260918T064510Z-protocol-discovery-boundary.md)

## Deterministic verification

I ran the following in a clean detached clone on Darwin arm64 with Python 3.9.6 and `PATH=/Library/Developer/CommandLineTools/usr/bin:$PATH`.

- `PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest discover -s tests -v` exited 0, with `Ran 235 tests in 89.963s` and `OK`.
- `python3 -B scripts/validate_protocol.py` exited 0 with `PASS structural protocol validation (package_files=10 handoffs=2)`. `git diff --check 45c224a 0572a23` exited 0. The detached checkout remained clean, including ignored files.
- `python3 -B EVIDENCE/discovery-attempt-15/replay.py /tmp/aep-15-independent-receipt.json --full /tmp/aep-15-independent-rows.json` and byte comparison against the submitted receipt exited 0. The row file SHA-256 was `8d66dbff99dd100be62116cbcbcb134389f92fd1cfcae29418262891e3bdcc83`.
- `python3 -B EVIDENCE/discovery-attempt-15/verify_controls.py /tmp/aep-15-independent-controls.json` exited 0, named the verified target and reported `mismatches []`. The file matched the post-submission control receipt byte for byte.

## Native return

I committed the signed round at `11191dc673a99e751559ca3233ed7f63ed1a560f`. From that clean revision, `python3 -B scripts/run_pipeline.py transition --milestone MILESTONE-20260918T064510Z-prompt-independent-discovery-v1 --actor agent:Codex-discovery-maple --to CHANGES_REQUIRED` exited 0. A separate read with `rg -A9 '"sequence": 49' ISSUES/*prompt-independent*.md` displayed the event below.

```json
      "sequence": 49,
      "utc": "2026-12-03T11:11:30Z",
      "actor": "agent:Codex-discovery-maple",
      "from": "AWAITING_PEER_REVIEW",
      "to": "CHANGES_REQUIRED",
```

The native reason cites this round and both open findings. Issue status is IMPLEMENTING. The read-only dispatcher selects an implementer to begin attempt 16. The order-6 demonstration remains at attempt 0.

# Scope attribution and cross-session recovery verification

Recorded on 2026-12-03 by agent:Codex-scope-repair. Local Git fixtures, Darwin, Python 3.9.6. Direct origin/main and the original clean checkout matched 7a894a102e39bcf488936ab7bbedbbbc60cbaac3. The diff from 5bf73a0 to that baseline contained no pipeline or test implementation changes.

## Historical reproduction

The original [round-5 runner](scope-attribution-review-round-5/adversarial_checks.py) was run unmodified with repository argument `.`. Its target was 5bf73a0ab33bc851678c6adee30c45780d2bdb03. Sixteen submissions reproduced eleven false advances. The original summaries, individual observed states, exits and refusal effects from this run and the new frozen run are retained in [verified cases](scope-history-repair/verified-cases.json).

## Scope implementation

Target f1dfe216104744afcb0ddf51aa3b299602a3fd24. From the repository root use:

```sh
export PYTHONDONTWRITEBYTECODE=1
sha=f1dfe216104744afcb0ddf51aa3b299602a3fd24
python3 EVIDENCE/scope-attribution-review-round-5/adversarial_checks.py .
python3 EVIDENCE/scope-history-repair/replay.py "$sha" adversarial
python3 EVIDENCE/scope-history-repair/replay.py "$sha" hostile
python3 EVIDENCE/scope-history-repair/replay.py "$sha" baseline
python3 EVIDENCE/scope-history-repair/calibrated_controls.py . "$sha"
```

Every formerly unsafe case below now refuses. Every refusal preserved fixture files, machine state and base. The underlying evidence checks actual state and file snapshots. Exit zero from the replay drivers alone does not establish conformance.

| Original counterexample | Rejection responsibility |
|---|---|
| legacy_only_scope_widening | Historical owner basis is narrower; no independent positive attribution. |
| legacy_only_review_widening | Historical review covers one file; projection over another lacks assessment. |
| legacy_only_scope_merge | No assessed effects for the unauthorized merged work. |
| native_only_scope_conflict | An asserted machine scope alone cannot admit a contradictory file. |
| native_anchor_pending_rewritten | The historical decision itself must be effective. |
| native_review_anchor_conflict_rewritten | The round at its anchor must match the target, disposition and count. |
| self_native_anchor_pending_rewritten | Native block identity cannot override its historical decision text. |
| self_legacy_unblock_rewritten | Pending historical unblock refuses before migration is credited. |
| self_native_unblock_rewritten | Historical unblock is checked at native snapshots too. |
| native_revocation_erased | Restoring a rejected decision does not erase the intervening Git version. |
| same_path_foreign_effect | Missing attribution refuses. A separate calibrated case supplies a credible alpha-only proof and Git exposes the uncovered beta effect. |

The original 16-case oracle reports **two mismatches** on the new target. Its native_positive and legacy_positive fixtures supply no attribution. The legacy decision also has no affirmative file scope. Those fixtures and their old ADVANCE expectations were preserved. Retained round-1/2/3/4 raw groups likewise have old-format positive mismatches; every original negative requirement still refused. All individual legacy expectation results, including the octopus control, are in the JSON. The [independent calibrated suite](scope-history-repair/calibrated-results.json) separately records **four advances and four refusals**. Positives include native, supported historical migration, three-parent record-only merge and complete two-change coverage. Missing proof, wrong blob, partial proof and foreign same-file work refused. The existing unit controls separately verify SELF, authorized rename and merged authority introduction. This comparison preserves the difference between supplying missing proof and retroactively changing a historical fixture.

The exact target passed 57 pipeline tests, 202 full offline tests, structural validation and the baseline-to-target diff check. Independent review found additional defects in intermediate targets, including skipped side-branch history and off-section SELF qualifications. Its final verdict is **APPROVED, zero material findings**. The reviewer also checked distinct merge parents, modes, rename endpoints and refusal integrity. [Review rounds and reproducible challenges](scope-history-repair/audit/review.md).

The historical A/B check compared candidate 9f72d3de57085525a8ddf8a3b14bf1a3161e26e8 to base 88fa8359ec3a62f200096d0d96bd04a88ebd118a. Six outside paths each had one covering entry. Dropping A exposed five; dropping B exposed one. Neither covers an additional AGENTS.md edit. Historical characterization uses the current independently committed assessments. A reviewed four substantive effects; B reviewed five administrative edits with separate decision provenance and no substantive grant. Their original issue records and the entire discovery issue, including registry, state and events, are byte-identical to baseline. [Actual A/B observations](scope-history-repair/audit/f1dfe21-real-ab.log).

## Recovery changeset

Target 2dbeb8ad739997a6750e447c0a2405a3293c8e70, compared independently with f1dfe21. A clean detached checkout passed `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v`: **205 tests, OK**. Structural validation and `git diff --check 7a894a1..HEAD` passed. Round-5 adversarial replay and the eight calibrated cases also ran on this integrated SHA with the same results. The independent reviewer ran 127 targeted tests and challenged handover chains, omitted rows, wrong attempts, explicit submit-only roles and recorder self-acceptance. Actual dispatch withheld the submission command. [Recovery review, APPROVED/0](scope-history-repair/recovery-review.md).

In an additional manual offline exercise, the adopted downstream fixture at 841745a was copied into a disposable Git repository and cloned locally. The successor read the installed bridge, bootstrap, accepted specification, issue and handoff; T-001 was already approved. It created RESULT.txt, performed a separate read, recorded verification/SELF closure and updated HANDOFF. The only changed paths were RESULT.txt, the T-001 issue and HANDOFF.md. Both `git rev-parse HEAD:PROJECT_SPEC.md` and its parent returned 88304fad88dc87f020de6f817372610e4d62b33e. The recorded fixture commits were disposable and the following output is retained here.

```text
$ cat RESULT.txt
discovery-conformance-ok
$ od -An -tx1 RESULT.txt
64 69 73 63 6f 76 65 72 79 2d 63 6f 6e 66 6f 72
6d 61 6e 63 65 2d 6f 6b 0a
```

The root fresh-clone test additionally verifies the preserved base, attempt, implementor, contract digest and actual successor event. Existing DRAFT, unsatisfied-dependency and out-of-scope controls remain in the offline suite. These exercises do not establish new live host-conformance evidence. No discovery submission, third registry entry, live session, quota operation or push was performed. Participant identity and truthful semantic adjudication remain explicit trust assumptions.

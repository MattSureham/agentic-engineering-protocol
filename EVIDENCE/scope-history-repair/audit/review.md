# Independent scope attribution review

Reviewer `agent:Codex-attribution-audit` did not implement these targets. Review began 2026-12-03 at 02:07 UTC in a detached local clone on Darwin with Python 3.9 and Git. The governing contract is root PIPELINE-010 and accepted pipeline ADR decision 7. The original owner decisions, Git objects, code, tests, and round 2, 3 and 5 records were available locally.

## Review of 90c9380b4800b4ee3b59c03fd496a4e2d396d88c

**CHANGES_REQUIRED. Four open material findings.**

1. The post-assessment walk omits newly merged commits that forked before the assessed source. A concurrent branch that added a neutral note to the owning issue did not trigger reassessment when merged. The full reachability difference includes the branch commit. The ancestry-path walk omits it. An honest reviewer of the earlier source had no access to that later record.
2. Owning-issue metadata takes the first section, including a fenced example, and ignores repeated live sections. That makes current status, review class and authority ambiguous.
3. The SELF decision checker credits a prior approval even when the same owner explicitly records its revocation. SELF has no independent semantic assessment in this version.
4. Registry metadata accepts an impossible date. A null actor causes an uncaught type exception instead of the documented schema diagnostic. The same type-safety concern applies to enum set lookups with array or object values.

The 57 pipeline tests passed. A separate Git tree oracle agreed on six parent-relative effects covering both merge parents, a file mode change, and the delete/add pair of a rename. Known A and B retain six uniquely covered paths, with five and one exposed when each entry is removed. The earlier uncalibrated independent-positive fixture has no attribution proof and refused. The source issue at 47a0cb4 records A's bounded decision, 79063cb accepts 9e8f6b2 with zero findings, and 610c672 records B's satisfied authority condition and separate execution gate. Nothing was submitted to the project pipeline.

## Review of f15c48755131dde9e28f177a7ac84c0be18910fc

**CHANGES_REQUIRED. Two open material findings.**

The new full reachability walk rejected the unassessed owning-issue change with no fixture file or lifecycle mutation. The companion record-only merge advanced with the same base. A fenced sample no longer displaced the current metadata and a duplicate live section refused. Findings 1 and 2 above are resolved in these controls. The explicit SELF withdrawal and malformed registry inputs in findings 3 and 4 remain.

## Reproduction and limitations

From the source worktree, point the harness at a clean checkout of the full displayed revision.

```sh
PYTHONDONTWRITEBYTECODE=1 python3 EVIDENCE/scope-history-repair/audit/independent_controls.py CHECKOUT FULL_REVISION
```

The review harness is independent of the implementer's case expectations. It uses standard fixture constructors, invokes actual CLI submissions for the two concurrent branch histories, compares snapshots on refusal, and inspects the metadata/decision validators directly. The Git effect oracle uses independent per-parent tree entries. Read the raw case, actual and expected fields in the revision log. A zero process exit indicates execution completed. The historical A/B check invokes the retained read-only historical component characterization. Labels and human semantic decisions retain their stated trust assumptions. All repositories and fixtures were local. No live probes ran.

## Review of b6c341f20dac0a1ebfa1e7b45bcdeb43e1aa77e4

**CHANGES_REQUIRED. One open material finding.**

The direct SELF check recognizes the dated owner decision and unblock field while ignoring other free-form passages in the same issue snapshot. A dated human-owner qualification appended under Activity history left the original owner section and unblock field unchanged. Submission advanced without independent interpretation. The protected historical record includes that later entry. Require a bounded canonical snapshot for the direct check and refer additional free-form qualifications to independent assessment.

The underlying independent semantic attribution of administrative effects is consistent with the clarified owner authority. B's new assessment preserves its original decision, separately acknowledges each subsequent decision, inventories exactly five own-issue changes, and carries empty substantive scope. The actual A/B characterization retained six uniquely covered paths and five/one removal behavior. Unchanged canonical SELF advanced and a withdrawn-then-restored original decision refused without mutation. Registry schema refusals were controlled. An independent rerun of the eight calibrated cases gave four expected advances, including the native, historical and octopus controls, and four expected refusals without mutation.

## Review of f1dfe216104744afcb0ddf51aa3b299602a3fd24

**APPROVED. Zero open material findings.** Recorded by `agent:Codex-attribution-audit` on 2026-12-03 at 02:17 UTC.

The whole-snapshot SELF check resolved the single remaining material finding. The unchanged canonical SELF document advanced. Both the appended signed qualification and the previously withdrawn-then-restored owner decision refused, preserving the original base, lifecycle state and fixture files. A concurrent side branch changing only evidence advanced and a concurrent issue edit absent from the assessed source refused without mutation. The tree oracle agreed on all six effects, including both merge parents, modes and rename endpoints.

I reran the calibrated controls against the exact Git target. The native, historical, octopus and complete two-edit cases advanced. Missing proof, wrong blob, incomplete coverage and the unrelated same-file effect refused with intact snapshots and bases. The three original uncalibrated positive fixtures refused for missing proof. The structural validator passed and `git diff --check 7a894a1..HEAD` was clean. The 57-test pipeline suite also completed on predecessor b6c341f. This review made no independent claim for a whole-suite rerun on f1dfe21.

The read-only A/B characterization at historical candidate 9f72d3d matched the explicit all-parent oracle and found six paths with exactly one covering entry each. Removing A exposes five and removing B exposes one. The historical contract and machine state were unchanged and the existing entries cannot cover an AGENTS.md change. Inspection of the original A/B records supports the two retrospective assessments within the clarified owner-approved model. B covers only its own administrative history and confers no authority for future sessions. Deliberately false reviewer judgments and cryptographic identification remain outside the stated assurance. No live actions or milestone transitions occurred.

Raw observations are in `f1dfe21.log`, `f1dfe21-real-ab.log`, and `f1dfe21-calibrated.json`. For A/B run `python3 EVIDENCE/scope-history-repair/independent.py CHECKOUT FULL_REVISION`; for calibrated controls run `python3 EVIDENCE/scope-history-repair/calibrated_controls.py CHECKOUT FULL_REVISION`. The two extra scenarios emitted by the historical A/B script have no attribution proof and both refuse on this target. The calibrated controls supply the independent positive evidence.

# Independent R5 follow-up review, final candidate

Reviewer `agent:Codex-r5-side-review` independently reviewed `aa08a2d89384239b2dc4b5d9edf05e5a94b95947` from a clean detached clone on Darwin arm64, Git 2.50.1 and Python 3.9.6. The reviewer did not implement the repair. Scope is canonical SELF F1 under PIPELINE-010 and accepted pipeline ADR decision 7. This ordinary issue review does not approve discovery or its next contract amendment.

**APPROVED. Zero open material findings.**

The original report's REJECTED side commit is reachable from the target but lies outside the anchor's ancestry path. The implementation checks changes to the SELF issue on every incoming parent edge, then reuses the existing historical and canonical record checks for each distinct version. This distinguishes a new or changed side record from an unrelated branch that inherited an older unchanged record. INDEPENDENT workflows retain their existing ancestry and independent post-assessment history checks. Inspection and tests found both prior intermediate-target regressions resolved within this scope.

The initial frozen baseline `fa9a54af729f3ea12b37225f78ac9f69a4802708` advanced all three original receipt cases. The [first review](independent-review.md) on `385f204166a80e9ae693678427705d9538ecba24` established the change fixed the SELF cases but rejected a legitimately assessed side note. The [second review](independent-review-ba725c3.md) on `ba725c3f6c05360d0e9a9aeb9ff199d15f2e157a` established that an inherited earlier distinct round still caused the same regression. Both earlier dispositions and their evidence are retained.

| Final-target procedure | Verified outcomes |
| --- | --- |
| Unmodified receipt runner, [raw results](self-review-artifacts.md) | Canonical SELF and the unrelated evidence-only branch advance. A same-decision structured rejection on the pre-approval fork refuses with exit 1 and no changed files, machine state or base. |
| Independent [three-parent graph controls](graph_challenge.py), [results](self-review-artifacts.md) | Inherited neutral drafts and a concurrent copy of the true decision advance. A new free-text note on the authority record later reverted on the sibling still requires independent interpretation. Refusal preserves the entire snapshot and base. |
| Independently assessed [documentation-only side note](reviewed_side_note.py) and [side note retaining an earlier round](prior_round_note.py) | Both positive cases again advance with their exact reviewed corrections and preserved bases. The former has no earlier round. The latter preserves an earlier change request on a distinct target which the corrected target satisfies. [First case](self-review-artifacts.md) and [second case](self-review-artifacts.md). |
| [Independent existing controls](self-review-artifacts.md) | A branch carrying only evidence advances. An issue note absent from an earlier assessment refuses as unexamined. The tree oracle verifies six parent-relative effects, including both merge parents, mode transitions and rename endpoints. Existing SELF withdrawal and qualification controls refuse without mutation. |
| [Calibrated controls](self-review-artifacts.md) | Four positive cases advance, including migration and octopus. Four negative cases refuse without mutation, including missing, wrong or partial proof. |
| [Historical A/B replay](self-review-artifacts.md) | Historical candidate 9f72d3d retains six singly owned paths. Removing each entry exposes five and one respectively. The historical contract and machine state are intact. |
| Structural and diff checks | The structural validator reports ten package files and two handoffs. git diff --check fa9a54a..aa08a2d exits 0. |

Use the commands in the first review with the final clone and the full SHA above; the second independent note variant takes the same one checkout argument. The supplied script's SHA-256 is 445041c379d57f0d2639ede86efad932a6549e032874846e7c22a14bd19ee1d3. All transition calls used disposable synthetic fixture repositories. This assessment does not authenticate synthetic identities, and no real discovery transition or live session occurred. Source and receipt remained unchanged. The external directory is subject to local cleanup.

The independent final-target run of `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests` passed all 205 tests. [Complete suite output](self-review-artifacts.md). Recorded 2026-12-03T03:30:06Z.

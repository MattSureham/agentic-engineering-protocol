# Independent R5 follow-up review

Reviewer `agent:Codex-r5-side-review` examined implementation commit `385f204166a80e9ae693678427705d9538ecba24` in a clean detached full clone. The reviewer did not implement it. Completed 2026-12-03T03:24Z, Darwin arm64, Python 3.9.6, Git 2.50.1. Scope is the post-publication F1 canonical SELF fix, including regressions of the common history checker. Original comparison commit is `fa9a54af729f3ea12b37225f78ac9f69a4802708`.

**CHANGES_REQUIRED. One open material finding.**

The supplied canonical SELF finding is resolved for the exercised histories. The original independent script recorded all three branches advancing on baseline. At the implementation commit, unchanged canonical SELF and an unrelated evidence side branch advance. The explicit REJECTED side history refuses with identical before/after files, complete machine state and attempt base. Side history is present in the full reachability difference and absent from ancestry-path. The original script SHA-256 is 445041c379d57f0d2639ede86efad932a6549e032874846e7c22a14bd19ee1d3. Raw observations are in supplied-baseline.json and supplied-fixed.json.

I constructed three separate three-parent merge histories. Two sibling branches fork from a checked-in, pre-approval draft. An unchanged inherited draft on both evidence-only branches advances. Copying the true canonical decision onto one sibling also advances. Recording a textual clarification on a sibling, then restoring the canonical version before the merge, refuses for a missing independent interpretation. The refusal preserves all files, the whole machine state and its base. graph_challenge.py and graph.json contain the executable input, each branch graph, issue text, independent ancestry checks and before/after observations.

## Open material regression

An INDEPENDENT owner issue on a fork from the actual reviewed target can receive a documentation note before the independent round is recorded on main. In the reproduced case the owning decision expressly authorizes correcting “alpah” to “alpha” in OTHER/amendment.md. The reviewed target contains that exact change. The documentation commit adds one neutral line to the separate issue, changes no substantive file and predates recording the independent decision in fixture construction order. Main records the approving round against the exact target. Both branches are merged retaining the original approval. A later named independent participant explicitly assesses the note in the merged source and binds the sole substantive effect to the correct parent, commit, path, modes and blobs. The decision and round at their anchors remain intact. There is no intervening contrary decision.

This native positive advances on the published baseline. At the candidate, it refuses with exit 2 and “no durable independent review round is recorded”. The shared historical check walks the pre-round sibling because the issue blob changed. It then requires the later review round to be present in that earlier, independent sibling. The recorded round was never removed. The parent-relative touch was a documentation update. The new restriction rejects the legitimate historical workflow allowed by PIPELINE-010/accepted ADR decision 7 and did not exist before the F1 fix. The refusal preserved fixture files, state and base. The earlier stale-assessment regression fixture correctly refuses when its assessment predates the note. The new control supplies a real subsequent assessment in the disposable fixture, with positive scope checked against known changes.

Preserve canonical SELF full-history verification. Resume acceptance when the supplied samples and three-parent SELF controls still conform and the separately assessed, supported INDEPENDENT positive again advances. Existing unassessed changes and genuine contradictory records must still refuse.

## Procedures and checks

All transitions occurred only in generated local test repositories. In a directory outside the repository, with separate detached clones named source (candidate) and baseline, run the following. Supply the original receipt script path.

```sh
export PYTHONDONTWRITEBYTECODE=1
python3 /path/to/aep-self-side-history-repro.py baseline
python3 /path/to/aep-self-side-history-repro.py source
python3 graph_challenge.py source
python3 reviewed_side_note.py baseline
python3 reviewed_side_note.py source
cd source
python3 -m unittest discover -s tests
python3 scripts/validate_protocol.py
git diff --check fa9a54af729f3ea12b37225f78ac9f69a4802708..385f204166a80e9ae693678427705d9538ecba24
python3 EVIDENCE/scope-history-repair/calibrated_controls.py . 385f204166a80e9ae693678427705d9538ecba24
python3 EVIDENCE/scope-history-repair/independent.py . 385f204166a80e9ae693678427705d9538ecba24
python3 EVIDENCE/scope-history-repair/audit/independent_controls.py . 385f204166a80e9ae693678427705d9538ecba24
```

Both original runner processes exited 0. New graph runner assertions passed. For the independent note control the workflow's actual transition exit and stderr are in note-baseline-complete.json and note-fixed-complete.json, alongside the exact side diff, parents, inspection source, basis and original round. Driver exit 0 records a completed experiment. The 205-test suite passed on the resumed run in 115.769s, see suite-resumed.log. The earlier interrupted partial suite.log is not a second test result. Structural validator passed (10 package files and two handoffs) and diff check exited 0. Eight calibrated examples conformed, four advances and four mutation-free refusals. Historical A/B had six paths covered by one entry each and five/one uncovered on removal, with the existing entries unable to cover an additional AGENTS.md effect. The prior Git tree oracle agreed on six effects including both merge parents, mode changes and rename endpoints. Further raw observations are in calibrated.json, historical-ab.log and earlier-controls.log.

The governing sources were PROJECT_SPEC.md PIPELINE-010, accepted pipeline ADR decision 7, root BOOTSTRAP.md, the owned issue, executable contracts, prior round evidence and the received follow-up. The clean source directory and both review drivers were never installed into the shared worktree. Independent identities in fixtures are synthetic. No live discovery submission or second-item effect composition was examined. The temp directory is subject to local cleanup. Preserve the report and reproducible controls if used for durable closure.

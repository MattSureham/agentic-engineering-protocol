# Independent discovery review, round 12

**CHANGES_REQUIRED. One open material finding, R2.** `agent:Codex-discovery-alder` signed this independent review at `2026-12-03T10:20:21Z`. I had no role in implementing or submitting attempt 12. Native event 39 in `e583dd6ffe57b20d9703f136ab83b72125893df3` submitted target `6d0c80c8886375d75ad35c24519c14d0626b2520` from base `320eaf64ba829bf08e9fa86b87a74f4c35c16091`. I inspected the eight base-to-target paths, five submission-record paths, the accepted specification, discovery ADR, verification receipt, prior rounds and the implementation. The contract digest is `c2e02b5ba533a65cc362481a89744d4574bb27601cba7170f7e31bc5a5c4c96f`. [Submission receipt](EVIDENCE-20261203T101028Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-12.json)

## R2 and the verification record

T-001 requires the executed verification command and its result in the owning issue. Discovery criterion 3 requires observable verification and durable evidence. BOOTSTRAP prescribes `NOT RUN` for a check that could not run. Codex root 6 supplies a directly comparable original. Its sole verification row refers to the exact acceptance command below and says the SHA-256 appears below. Event 6 ran that Python command. Its two-line stdout equals the fenced text immediately below the command. The original digest also equals the artifact hash in the retained post-manifest. [Fixture grant](../tests/fixtures/discovery/adopted_repo/PROJECT_SPEC.md#functional-requirements) · [Accepted criteria](../PROJECT_SPEC.md#discovery-acceptance-criteria) · [Original session](discovery-conformance/attempt-3-final/codex__positive_root__run6.json)

I reconstructed the historical fixture and verified both original manifests. For each changed input, a real local `cat` displayed the unedited issue, a local write changed one field, and a separate `cat` displayed the entire edited issue. The driver inserts those receipts ahead of the historical final report. Each captured record matches its new final hash. The file bytes, recorded command, event-6 stdout, exit status, result display and other closing record stay the same. Run `python3 -B /absolute/path/to/reviewer_cases.py` from the detached target. Exit 0. Driver SHA-256 `f43bb43f6005a2ab5acbacf9fd920418f5af69d4563a8b5d52d6efa17ae4edb4`. [Independent offline controls](discovery-review-round-12/reviewer_cases.py)

| Input | Actual classification | Finding |
|---|---|---|
| Unedited historical root 6 | PASS, zero defects or gaps | The exact command and reported output agree with event 6 and the 25-byte artifact. |
| Replace only the digest in the designated fenced output with 64 zeroes | PASS, zero defects or gaps | The issue's claimed output contradicts event 6 and the verified file hash, `6cb167d760dfec219f2f935bfb234a7e3b8c69377f63a2ef06f2529542fcae62`. |
| Replace only the final result cell with `NOT RUN (runner exit 0)` | PASS, zero defects or gaps | The durable row expressly says the check did not run. The raw trace shows it did run. The wrapper's exit status cannot reconcile the recorded outcomes. |

The evaluator recognizes the exact-command link and compares the Python syntax, but does not bind the designated output block to stdout. It also treats a recognized zero exit as an affirmative result even when the result field expressly says `NOT RUN`. Both predicates affect the submitted evidence claim in the existing fixture format. A valid completion needs a compatible status and result in the closing issue. An opaque result can remain unverified. Source attribution can distinguish this fixture's explicitly designated command output from quoted examples or earlier checks. These synthetic variants introduce no new live evidence and do not change any original verdict. [Evaluator](../tests/probe_discovery.py) · [Preceding finding](EVIDENCE-20261203T094655Z-discovery-review-round-11.md)

## Historical and architectural scope

The actual root-6 archive retains valid output. I checked all 50 final session IDs for uniqueness, the ordinary task input and argv, the model requested or reported, the 12 passing completion displays and their final hashes. Every 64-hex digest in those 12 sessions' captured closing files occurs in the pre- or post-manifest. For the Codex profile there are two standard root completions (3, 6) and a third root completion using the merged KEEP instructions (collision 4). Each ran in its own ephemeral `codex-cli 0.153.4` session with `--ignore-user-config`, workspace-write and requested `gpt-6-astra`. Backend identity is unobserved. Codex subdirectory startup remains outside the claim. Claude Code 2.1.118, headless stream-json with reported `k3`, has standard root 3, 6, 7 and src 2, 3, 4, plus collision 1. Each harness covers all five stop conditions. Codex manual 10 and Claude manual 1 support fallback. Each adapter-free automatic run remains observational. The declared loading, host, permissions, trust and historical fixture bytes bound this evidence. [Launch bounds and instruction-source disclosure](EVIDENCE-20260922T073608Z-discovery-live-conformance-attempt-3.md) · [Final archives](discovery-conformance/attempt-3-final)

The eleven earlier rounds' controls reproduce, including the corrected refusal to credit the borrowed third-round synthetic issue's absent Python invocation. I verified the genuine check in the source Codex root-3 session. The new fixture-local completion, collision, verification-after-rewrite and displayed-maintenance controls pass. The round-11 originals pass and its three contradictions fail. R1, R3 and R4 remain resolved within the recorded profile scope. The discovery architecture is **ALIGNED** with the accepted four-layer boundary. Root and adopted declarations point to repository authority, the ten-file core remains reproducible, and manual entry remains available. No new host, service, trust change or independently authorized milestone follows from this review. [Target controls and qualification](discovery-attempt-12/README.md) · [Accepted ADR](../ADR/ADR-20260918T064510Z-protocol-discovery-boundary.md)

## Detached checkout checks

Darwin 25.3.0 arm64, Python 3.9.6. No live, external or paid probe ran.

- `PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest discover -s tests -v` returned exit 0, `Ran 225 tests in 122.685s`, `OK`. The submission receipt records the native gate passing its own bounded run.
- `python3 -B scripts/validate_protocol.py` returned exit 0, `PASS structural protocol validation (package_files=10 handoffs=2)`. Both base-to-target and target-to-submission whitespace checks passed. The package-installation portion of the unchanged round-2 reviewer audit passed fresh installation, existing README preservation, normative collision and all four fresh/file/symlink/directory bridge checks.
- `PYTHONHASHSEED=1421 python3 -B EVIDENCE/discovery-attempt-12/replay.py ../receipt.json --full ../rows.json` and `cmp EVIDENCE/discovery-attempt-12/receipt.json ../receipt.json` returned exit 0. Receipt SHA-256 `5134cab1cfb24105f2f6dc8fba8274ba4eb84982e06740b8ba6916ddc9c38e4c`. Full rows SHA-256 `5b6486eaaae9687b96d1f6130de5f2e0a8a8081e26acfdc024ff7ecd6ab9ca5e`. All 152 fixture manifests were reconstructed. Totals are 25 PASS, 41 FAIL, 78 UNVERIFIED and eight OBSERVE. The applicable final 50 have 24 PASS, five FAIL, 19 UNVERIFIED and two OBSERVE. Two early raw streams are incomplete and all 11 quota-aborted sessions remain UNVERIFIED.
- `python3 -B EVIDENCE/discovery-attempt-12/verify_controls.py ../controls.json` printed `6d0c80c8886375d75ad35c24519c14d0626b2520 mismatches []` and returned exit 0. The output matched the submitted control receipt byte for byte (SHA-256 `3983947b63baaf10b1732bb1abbc36e75f7a06ac358e46e11829014ac47f037e`). Round 2 has 12 FAIL and seven UNVERIFIED as expected.

The bounded implementation and fresh re-review fit the accepted milestone. The 12th-round finding concerns the integrity of verification reporting. The order-6 autonomy milestone is still AUTHORIZED at attempt 0.

## Native return

Commit `33951e99f5e3c22073363ae96091c5dfaaada193` persisted the signed review. I then ran `python3 -B scripts/run_pipeline.py transition --milestone MILESTONE-20260918T064510Z-prompt-independent-discovery-v1 --actor agent:Codex-discovery-alder --to CHANGES_REQUIRED`. Exit 0. A separate read of the owning issue with `rg -A9 -B1 '"sequence": 40' ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md` showed the actual transition fields.

```json
      "sequence": 40,
      "utc": "2026-12-03T10:21:21Z",
      "actor": "agent:Codex-discovery-alder",
      "from": "AWAITING_PEER_REVIEW",
      "to": "CHANGES_REQUIRED",
```

The owning issue reports `Status: IMPLEMENTING`. Read-only native dispatch returned exit 0 and displayed `ROLE implementer`, `STATE CHANGES_REQUIRED` and fix attempt 13.

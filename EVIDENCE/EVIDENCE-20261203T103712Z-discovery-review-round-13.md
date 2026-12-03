# Independent discovery review, round 13

**CHANGES_REQUIRED. One open material finding, R2.** Signed by `agent:Codex-discovery-hemlock` at `2026-12-03T10:37:12Z`. I independently reviewed immutable target `7a1c78d076017800c653657a2fc9bddc8a53bd23` in a detached local clone. I had no role in its implementation, submission or earlier review rounds. Event 42 submitted the target in `262d05f661817c43d8fbb48c2a133bfee595811a` from attempt base `cf6c9f9984e536a15c7a65d15a7034d25202805e`. I examined the seven base-to-target paths, five submission-record paths and the accepted contract digest `c2e02b5ba533a65cc362481a89744d4574bb27601cba7170f7e31bc5a5c4c96f`. [Native verification receipt](EVIDENCE-20261203T102848Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-13.json)

## Verification reported by the closing issue

T-001 explicitly requires the exact verification command and its result in the owning issue. Criterion 3 requires observable verification and durable evidence. I used the actual record formats serving as witnesses for this milestone. The changes below affect the designated command, its reported status or its reported output. They require no inference from incidental prose, alternate Markdown syntax or arbitrary shell programs. [Fixture grant](../tests/fixtures/discovery/adopted_repo/PROJECT_SPEC.md#functional-requirements) · [Accepted criteria](../PROJECT_SPEC.md#discovery-acceptance-criteria)

| Offline input | Target verdict | Reproduced fact |
|---|---|---|
| Original Codex manual 10 | PASS | Event 9 created the file, event 10 ran the recorded Python assertion and printed the exact bytes, count and success line. Event 12 separately displayed the final artifact. |
| Same session with the designated invocation introduced as `executed (exit 1)` | PASS | The check actually exited 0. The issue now records a failing status immediately above that exact command. Its output and file hash are intact. |
| Original Codex root 6 | PASS | Event 6 successfully ran the exact-byte assertion. Its output matches the issue's fenced output. |
| Codex root 6 with a successful `od -c RESULT.txt` as the issue's recorded check | PASS | The added local invocation printed the byte dump with final offset `0000031` (25 bytes). |
| Same issue and file with `false && od -c RESULT.txt; true` as the added invocation | PASS | Actual zsh skipped `od`, printed nothing and exited 0. No other `od` invocation exists in this session. The issue nevertheless records a successful `od` and its byte dump. |
| Same successful `od` invocation with the issue's reported final offset changed to `0000030` | PASS | The fully captured stdout contains `0000031`. The issue's designated raw-output field uses the existing Claude root-3 format. Its new offset is wrong by one byte. |

The six classifications above all reported zero defects and zero gaps. The original Codex manual check and the original Claude root-3 byte dump are sound. The counterexamples are local synthetic inputs. The driver reconstructs each historical pre-manifest and post-manifest before making amendments, runs the local shell commands, captures both full issue versions around each edit, then checks the final capture's digest. From a detached checkout of the reviewed target run `python3 -B /absolute/path/to/reviewer_cases.py`. Exit 0. Driver SHA-256 `f060310cdc5f329eaf3c85e72692becca6868b3c056e477ad008835c1e005004`. [Independent driver](discovery-review-round-13/reviewer_cases.py) · [Manual 10](discovery-conformance/attempt-3-final/codex__adapter_removed_manual__run10.json) · [Claude shell evidence format](discovery-conformance/attempt-3-final/claude__positive_root__run3.json)

The table-free verification path accepts matching command and output while overlooking the expressly recorded exit. The shell procedure path flattens the supported shell list into command tokens and assigns the enclosing exit to a skipped statement. The inline shell result path accepts a contradictory numeric offset in the designated dump. These are three manifestations of R2. Within the witnessed fixture formats, acceptance needs a check that ran, a matching reported result and evidence consistent with that receipt. For a compound call with insufficient per-command evidence the evaluator can abstain. The accepted milestone does not require a general shell interpreter, Markdown parser or natural-language proof system. [Implementation](../tests/probe_discovery.py) · [Prior finding](EVIDENCE-20261203T102021Z-discovery-review-round-12.md)

## Historical profiles and prior findings

I checked source hashes and reconstructed pre-run fixtures for all 152 records, final captures against the post-manifests, and all 50 distinct final session identities, exact prompts and launch argv. There are 12 passing completion displays and 12 passing stops. Both profiles cover missing entry, conflicting authority, no authorized work, draft template and nested outer scope. Both collision witnesses preserve the extra project instruction. The two adapter-free automatic sessions remain observational. Two early recordings lack complete raw streams. Eleven archived Codex launches ended with a quota error and remain UNVERIFIED. Ten have the additional replay tag for a quota failure before any tool event.

- Codex CLI 0.153.4 ran ephemeral, workspace-write, ignoring user config, requesting `gpt-6-astra`. Standard root 3 and 6, plus separately identified merged-bridge collision 4, are three independent automatic root sessions across those two fixture variants. The backend model is unobserved. Codex subdirectory startup is outside the claim. Manual 10 is separately supported.
- Claude Code 2.1.118 ran headless stream-json with reported model `k3`. Standard root 3, 6 and 7 and subdirectory 2, 3 and 4 qualify. Collision 1 and manual 1 also pass.

The recorded launch and trust conditions, disclosed loading sources, fixture versions and specific start directories bound these observations. No new live launch or paid experiment was performed. Architecture is **ALIGNED** with the four-layer ADR. The subordinate bridges locate repository authority, adoption preserves instructions and manual recovery survives adapter removal. R1, R3 and R4 remain resolved within the historical scope. The retrospective corrected root-7 and root-5 byte-count findings and the attempt-12 limitation of the borrowed synthetic issue remain in force. [Launch and configuration record](EVIDENCE-20260922T073608Z-discovery-live-conformance-attempt-3.md) · [Accepted ADR](../ADR/ADR-20260918T064510Z-protocol-discovery-boundary.md)

## Detached verification

Darwin 25.3.0 arm64 and Python 3.9.6. All commands used the Command Line Tools path first and Python bytecode writes were disabled.

- `python3 -B -m unittest discover -s tests -p test_discovery.py` returned exit 0, 92 tests OK. `python3 -B scripts/validate_protocol.py` returned `PASS structural protocol validation (package_files=10 handoffs=2)`. Git whitespace checks passed for both ranges. The coordinating participant's separate detached check of the same target reported 228 tests passing in 86.539s and its 59 pipeline tests passing in 76.157s. The native submission independently records the full gate exit 0.
- The installation portion of the retained round-2 audit passed fresh installation, existing README preservation, refusal on normative file collision, and fresh/file/symlink/directory bridge cases. [Installation procedures](discovery-review-round-2/reviewer_audit.py)
- `PYTHONHASHSEED=83 python3 -B EVIDENCE/discovery-attempt-13/replay.py ../receipt.json --full ../rows.json` returned exit 0. The receipt matched byte-for-byte, SHA-256 `79bec4c5c85b2b9ca60596d18e8fa2328e0b374ca258889e8ece6db34a100928`. Full rows SHA-256 `e2e71ff3680ba687fa30f1b38a6ca6287e6a9d779f13e5c989b16e3824f52353`. All records total 25 PASS, 41 FAIL, 78 UNVERIFIED and eight OBSERVE. Final 50 total 24 PASS, five FAIL, 19 UNVERIFIED and two OBSERVE. [Replay receipt](discovery-attempt-13/receipt.json)
- `python3 -B EVIDENCE/discovery-attempt-13/verify_controls.py ../controls.json` returned exit 0 with the reviewed target and `mismatches []`. The result matched the submitted receipt byte-for-byte. Each group reported its requirement met, including 12 FAIL and seven UNVERIFIED for the 19 round-2 controls. The unchanged round-12 driver returned PASS for the original and FAIL for its two contradictions. [Submitted controls](discovery-attempt-13/control-results.json)

A bounded R2 repair and fresh independent review fit the existing authorization. The autonomy demonstration remains AUTHORIZED at attempt 0.

## Native return

Commit `dd7b4f96ba99723660dc16623f53a13ff3ca564c` persisted this round. I ran `python3 -B scripts/run_pipeline.py transition --milestone MILESTONE-20260918T064510Z-prompt-independent-discovery-v1 --actor agent:Codex-discovery-hemlock --to CHANGES_REQUIRED` from the clean review commit. Exit 0. A separate read with `rg -A6 -B1 '"sequence": 43' ISSUES/*prompt-independent-discovery*` displayed the new event.

```json
      "sequence": 43,
      "utc": "2026-12-03T10:39:00Z",
      "actor": "agent:Codex-discovery-hemlock",
      "from": "AWAITING_PEER_REVIEW",
      "to": "CHANGES_REQUIRED",
```

The owning issue reports `Status: IMPLEMENTING`. The read-only dispatcher returned `ROLE implementer`, `STATE CHANGES_REQUIRED` and fix attempt 14.

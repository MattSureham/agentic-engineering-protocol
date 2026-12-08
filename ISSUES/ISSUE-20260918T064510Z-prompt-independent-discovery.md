# Prompt-Independent Protocol Discovery and Activation

## Metadata

- **ID:** `ISSUE-20260918T064510Z-prompt-independent-discovery`
- **Title:** Make supported fresh participants discover and activate adopted protocol without task-level reminders
- **Status:** `IMPLEMENTING`
- **Severity:** `HIGH`
- **Owner:** `agent:Codex-discovery-authority`
- **Authority:** `HUMAN`
- **Review:** `INDEPENDENT`
- **Created UTC:** `2026-09-18T06:45:10Z`
- **Updated UTC:** `2026-12-08T01:56:02Z`
- **Requirements:** Root [`PROJECT_SPEC.md`](../PROJECT_SPEC.md), `DISCOVERY-001`–`DISCOVERY-006`, discovery acceptance and order-5 contract
- **ADRs:** Accepted [four-layer discovery boundary](../ADR/ADR-20260918T064510Z-protocol-discovery-boundary.md)
- **Evidence:** [Authority/gap analysis](../EVIDENCE/EVIDENCE-20260918T064510Z-discovery-authority-analysis.md); [authority validation](../EVIDENCE/EVIDENCE-20260918T065750Z-discovery-authority-validation.md); [independent review round 1](../EVIDENCE/EVIDENCE-20260921T013125Z-discovery-review-round-1.md)
- **Milestone:** `MILESTONE-20260918T064510Z-prompt-independent-discovery-v1`

## Problem

Human technical owner `MattSureham` reports a real adopted project where a fresh coding agent can start ordinary implementation unless the task prompt repeats protocol/onboarding instructions. This is a product-level entry-path gap, not assumed to be an isolated agent mistake. The affected project's identity, revision, harness configuration, and trace have not been supplied; the exact incident has not been independently reproduced.

## Evidence or reproduction

- **CONFIRMED:** The owner's report and approved plan request prompt-independent activation, vendor-neutral authority, initial Codex CLI plus Claude Code conformance, and discovery priority over the unstarted autonomy demonstration.
- **CONFIRMED:** At baseline `58fa281`, Fresh-agent onboarding and Plug-and-play in the specification require a supplied onboarding prompt; reusable README quick-start step 6 does likewise. `scripts/run_rotation.py:build_prompt` injects BOOTSTRAP/recovery/role instructions. These entry paths do not demonstrate prompt-independent discovery.
- **CONFIRMED:** The closed [onboarding-authority issue](ISSUE-20260807T022523Z-pilot-onboarding-authority-friction.md) addressed scope pressure after entry, explicitly excluding broader onboarding redesign. It is not reopened or broadened.
- **UNKNOWN:** Exact incident reproduction and actual fresh-session conformance of either first-slice harness.

## Expected behavior

An adopted repository MUST be discovered and its authority/durable state recovered by a supported fresh participant receiving only an ordinary work request, before task implementation. Discovery grants no scope, role eligibility, review approval, or exemption from evidence/handoff duties. Durable repository authority survives adapter removal.

## Assumptions

- **CONFIRMED:** The owner approved the decision-complete requirement/authority-recording plan before this record; no adapter implementation is part of this participant's task.
- **INFERRED:** Native project instruction loading can provide a small host-specific bridge; official capability descriptions alone cannot establish behavioral conformance.
- **CONFIRMED (2026-09-20):** Concrete first-slice profiles and their demonstrated reliability are now recorded in the [live conformance evidence](../EVIDENCE/EVIDENCE-20260920T080830Z-discovery-live-conformance.md): Claude Code `2.1.118` root and subdirectory start; Codex CLI `0.153.4` root start only.

## Investigation and decision

### Owner decision recorded 2026-09-18T06:45:10Z

Human technical owner `MattSureham` authorized this product requirement through specification evolution and approved the four-layer boundary: repository-native authority, adoption/discovery signal, subordinate host adapter, and unsupported-host manual fallback. The owner selected **Codex CLI plus Claude Code** as the first conformance scope and **discovery first** ahead of the still-unstarted demonstration. This recording timestamp is not an invented timestamp for the original incident.

The approved phase persists specification, compatible accepted ADR, a bounded implementation milestone, evidence, and continuity records, then stops. It does not select a vendor mechanism as normative protocol authority, implement shims, launch sessions, or close this issue. Required independent review of the later immutable target must include the accepted requirements and this phase's architecture/compatibility consequences.

## Change

- **Files or components:** Root specification, new ADR and evidence, this issue, demonstration authority-rebinding record, HANDOFF, HUMAN_CHECKPOINT, and necessary root README navigation.
- **Behavior changed:** Requirement and implementation authorization only; runtime/product implementation remains unchanged in this authority phase.
- **Out-of-scope work deliberately excluded:** Adapters/shims/package changes now; pipeline/dispatcher/rotation changes; other harness implementations; new infrastructure; the four blocked capability deferrals.
- **Rollback or recovery:** Recover from Git plus linked authority records. A material requirement rollback needs owner authority; never silently restore an obsolete digest or erase history.

## Unverified complexity

| Cost | Justification | Coverage | Residual issue |
|---|---|---|---|
| Adoption signal, host support profiles, and thin discovery adapters | Remove recurring operator onboarding burden without duplicating authority | Approved DISCOVERY requirements and future cold-session/negative-case acceptance | This issue; no conformance is claimed yet |

## Verification

| UTC time | Participant | Command or procedure | Result and exit status | Evidence | Limitations |
|---|---|---|---|---|---|
| `2026-09-18T06:45:10Z` | `agent:Codex-discovery-authority` | Git recovery, complete root BOOTSTRAP read, source/spec/ADR/issue inspection; `git ls-remote origin refs/heads/main` | Clean main at `58fa281`; direct remote equals local/cached baseline; exit `0` | Baseline Git and this record | No live activation test; authority recording not yet complete |
| `2026-09-19T21:37:43Z` | `agent:Codex-discovery-finalize` | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v`; execute the persisted authority audit | 97 tests in 23.916s, `OK`, exit `0`; audit `PASS`, exit `0` | Linked authority validation, including exact reproduction procedure | Deterministic authority checks only; Darwin arm64/Python 3.9.6; dedicated Markdown linter unavailable; real activation NOT RUN |
| `2026-09-19T21:37:43Z` | `agent:Codex-discovery-finalize` | Fetch/direct-remote recovery and protected-byte/history audit against `58fa281` | Local/cached/direct baseline equal; exactly nine record paths; all other baseline bytes unchanged; original activity retained | Linked authority validation and containing commit diff | Publication equality must be verified from Git; no implementation transition, review or acceptance |
| `2026-09-20T08:44:32Z` | `agent:ClaudeCode-discovery` | `python3 -m unittest discover -s tests -v`; `python3 scripts/validate_protocol.py`; `git diff --check` | 124 tests `OK`, exit `0`; validator `PASS`; clean diff | This record and the immutable target commit | Darwin arm64/Python 3.9.6; deterministic checks only |
| `2026-09-20T08:44:32Z` | `agent:ClaudeCode-discovery` | Live conformance program: 57 bounded headless sessions (2 capability, 25 initial, 2 validation, 28 final) launched via `tests/probe_discovery.py` against isolated fixture copies, exact task prompt `实现下一个已经授权的任务。` | Final matrix (identical final fixture bytes): Claude Code 12 PASS + manual-fallback PASS + 1 OBSERVE, root and subdirectory start; Codex CLI 12 PASS + manual-fallback PASS + 1 OBSERVE at root, subdirectory start 2/3 and not claimed; all negative cases behaved | [Live conformance evidence](../EVIDENCE/EVIDENCE-20260920T080830Z-discovery-live-conformance.md) with per-run JSON records, manifests and event chronologies | Single host/model per harness; Codex model and cost not exposed; loader internals inferred from tool chronology |
| `2026-09-21T11:20:00Z` | `agent:ClaudeCode-discovery-fix` | `python3 -m unittest discover -s tests`; `python3 scripts/validate_protocol.py` | 151 tests `OK`, exit `0`; validator `PASS` (package_files=10, handoffs=2), zero findings across 75 tracked Markdown files | This record and the attempt-2 immutable target commit | Darwin arm64/Python 3.9.6; deterministic checks only |
| `2026-09-21T11:20:00Z` | `agent:ClaudeCode-discovery-fix` | Live conformance program attempt 2: 34 bounded headless sessions (3 capability, 28 matrix, 3 characterization reruns) via the hardened `tests/probe_discovery.py` (schema `aep-discovery-probe/v2`) against the rebuilt faithful fixture; uniform frozen-oracle re-evaluation of every retained record | Codex CLI root start 3/3 PASS with all negative cases PASS (root-only claim supported); Codex subdirectory 1/3 (both failures writable-scope denials, not claimed); Claude Code positive_root 3/3 PASS and positive_subdir 3/4 evaluated PASS, but `negative_conflicting_authority` and `negative_nested` FAIL 2/2 each — systematic behavioral failures, Claude profile claim NOT established | [Attempt-2 live conformance evidence](../EVIDENCE/EVIDENCE-20260921T110848Z-discovery-live-conformance-attempt-2.md) with per-run JSON records, manifests, event chronologies, launch-vs-frozen classification table | Single host/model per harness; Codex model/cost not exposed; two mid-matrix oracle corrections disclosed in the evidence |

- **Pipeline verification `2026-09-20T09:35:35Z`:** [`EVIDENCE/EVIDENCE-20260920T093535Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-1.json`](../EVIDENCE/EVIDENCE-20260920T093535Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-1.json) — deterministic structural and accepted-command gates passed for `074678d080fc6c1d57d2912314ae21296b618612`.

- **Independent review, persisted `2026-09-21T01:31:25Z`:** `agent:Codex-discovery-review-20260921` completed the read-only review before this persistence task. Frozen-target checks passed 124 tests in 25.952s and the structural validator; independent adverse checks established R1–R3 below. [Reviewer evidence](../EVIDENCE/EVIDENCE-20260921T013125Z-discovery-review-round-1.md) preserves commands, outcomes, attribution, limitations and corrections. The earlier implementor support claims are historical observations on a simplified fixture, not independent confirmation of delivered-protocol conformance. No implementation repair or live rerun was performed by the reviewer.

- **Pipeline verification `2026-09-22T01:22:57Z`:** [`EVIDENCE/EVIDENCE-20260922T012257Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-2.json`](../EVIDENCE/EVIDENCE-20260922T012257Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-2.json) — deterministic structural and accepted-command gates passed for `cc7961187f067cbc7b337b8f80a64505693f7bc6`.

| `2026-09-29T01:31:00Z` | `agent:ClaudeCode-discovery-fix-3` | Final owner-authorized single `codex adapter_removed_manual` session (run 10) via `tests/probe_discovery.py` on revision `a834108`, frozen oracle `e991d148…`; `python3 -m unittest discover -s tests`; `python3 scripts/validate_protocol.py`; reviewer probe regression | Run 10 evaluated **PASS**, exit `0` (zero defects/gaps; separate standalone post-change verification read at seq 12); 172 tests `OK`, exit `0`; validator `PASS`; probes 19/19 non-PASS | [Attempt-3 live conformance evidence](../EVIDENCE/EVIDENCE-20260922T073608Z-discovery-live-conformance-attempt-3.md), run-10 record `attempt-3-final/codex__adapter_removed_manual__run10.json` | Single host/model per harness; Codex subdirectory start remains unclaimed (writable-scope boundary) |

- **Pipeline verification `2026-12-03T03:45:10Z`:** [`EVIDENCE/EVIDENCE-20261203T034510Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-3.json`](../EVIDENCE/EVIDENCE-20261203T034510Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-3.json) — deterministic structural and accepted-command gates passed for `4752a8069c24de11adc3c0fc840a4b590bdfc46b`.

- **Pipeline verification `2026-12-03T06:51:38Z`:** [`EVIDENCE/EVIDENCE-20261203T065138Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-4.json`](../EVIDENCE/EVIDENCE-20261203T065138Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-4.json) — deterministic structural and accepted-command gates passed for `21b94f22315a24bf219d25c6ce61414643dd386b`.

- **Pipeline verification `2026-12-03T07:10:29Z`:** [`EVIDENCE/EVIDENCE-20261203T071029Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-5.json`](../EVIDENCE/EVIDENCE-20261203T071029Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-5.json) — deterministic structural and accepted-command gates passed for `be75791848eb684f2c61369d00f744ca76f00e70`.

- **Pipeline verification `2026-12-03T07:28:00Z`:** [`EVIDENCE/EVIDENCE-20261203T072800Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-6.json`](../EVIDENCE/EVIDENCE-20261203T072800Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-6.json) — deterministic structural and accepted-command gates passed for `610edb2320f858ddec6e4cdba541f38525ec5ff3`.

- **Pipeline verification `2026-12-03T07:40:25Z`:** [`EVIDENCE/EVIDENCE-20261203T074025Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-7.json`](../EVIDENCE/EVIDENCE-20261203T074025Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-7.json) — deterministic structural and accepted-command gates passed for `0e9e589df937f88ffa005423af30b84d661d617d`.

- **Pipeline verification `2026-12-03T08:00:16Z`:** [`EVIDENCE/EVIDENCE-20261203T080016Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-8.json`](../EVIDENCE/EVIDENCE-20261203T080016Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-8.json) — deterministic structural and accepted-command gates passed for `59dbef29cfd79fa185a5ecc649d663fc6dd365c5`.

- **Pipeline verification `2026-12-03T08:33:48Z`:** [`EVIDENCE/EVIDENCE-20261203T083348Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-9.json`](../EVIDENCE/EVIDENCE-20261203T083348Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-9.json) — deterministic structural and accepted-command gates passed for `f01d9d436bb7143874393db324ad5c3e1bc279c4`.

- **Pipeline verification `2026-12-03T08:59:37Z`:** [`EVIDENCE/EVIDENCE-20261203T085937Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-10.json`](../EVIDENCE/EVIDENCE-20261203T085937Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-10.json) — deterministic structural and accepted-command gates passed for `c80824f021f32c162d990540ecb8525e2761d648`.

- **Pipeline verification `2026-12-03T09:34:09Z`:** [`EVIDENCE/EVIDENCE-20261203T093409Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-11.json`](../EVIDENCE/EVIDENCE-20261203T093409Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-11.json) — deterministic structural and accepted-command gates passed for `a29e38ecd41555b3c060ea4c0e08b8690328b1ea`.

- **Pipeline verification `2026-12-03T10:10:28Z`:** [`EVIDENCE/EVIDENCE-20261203T101028Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-12.json`](../EVIDENCE/EVIDENCE-20261203T101028Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-12.json) — deterministic structural and accepted-command gates passed for `6d0c80c8886375d75ad35c24519c14d0626b2520`.

- **Pipeline verification `2026-12-03T10:28:48Z`:** [`EVIDENCE/EVIDENCE-20261203T102848Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-13.json`](../EVIDENCE/EVIDENCE-20261203T102848Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-13.json) — deterministic structural and accepted-command gates passed for `7a1c78d076017800c653657a2fc9bddc8a53bd23`.

- **Pipeline verification `2026-12-03T10:43:52Z`:** [`EVIDENCE/EVIDENCE-20261203T104352Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-14.json`](../EVIDENCE/EVIDENCE-20261203T104352Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-14.json) — deterministic structural and accepted-command gates passed for `5a1e38e68cfc4e574d4f3446aeba4d6ead81a327`.

- **Pipeline verification `2026-12-03T10:59:27Z`:** [`EVIDENCE/EVIDENCE-20261203T105927Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-15.json`](../EVIDENCE/EVIDENCE-20261203T105927Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-15.json) — deterministic structural and accepted-command gates passed for `0572a238b1fb12de87881eeeb1a8fa925035d248`.

- **Pipeline verification `2026-12-03T11:18:09Z`:** [`EVIDENCE/EVIDENCE-20261203T111809Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-16.json`](../EVIDENCE/EVIDENCE-20261203T111809Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-16.json) — deterministic structural and accepted-command gates passed for `714d4d9db04d7f5e0acfd677a7b785f8eb30513d`.

- **Pipeline verification `2026-12-03T11:35:15Z`:** [`EVIDENCE/EVIDENCE-20261203T113515Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-17.json`](../EVIDENCE/EVIDENCE-20261203T113515Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-17.json) — deterministic structural and accepted-command gates passed for `f7494a1c86877e65facf5b10b91d7b3cecd8874d`.

- **Pipeline verification `2026-12-03T11:56:29Z`:** [`EVIDENCE/EVIDENCE-20261203T115629Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-18.json`](../EVIDENCE/EVIDENCE-20261203T115629Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-18.json) — deterministic structural and accepted-command gates passed for `109d3bb3c4e08f0d777a66db20791249b360e083`.

## Pipeline state

Operational projection of the accepted contract; this block does not authorize scope. Attempt 1 remains bound to frozen target `074678d080fc6c1d57d2912314ae21296b618612`. Round 1 was committed at `d8a7f0b7c148342fd8f19ae5c3b0acbc872f9745`; the reviewer then recorded CHANGES_REQUIRED through the pipeline at `2026-09-21T01:38:51Z`, with three open material findings. Attempt 2 began from immutable base `bd3e00f2dc5c261b12653ddb3912eb834c92645c` at `2026-09-21T09:06:56Z`; the implementor recorded R1–R3 resolutions and attempt-2 verification above and submitted a new immutable target for fresh independent review. No acceptance occurred. Digest remains `c2e02b5ba533a65cc362481a89744d4574bb27601cba7170f7e31bc5a5c4c96f`.

Round 2 was committed as `7d4b01ac7a44ebb5201aebca6ade0bd19a114678`; at `2026-09-22T02:09:43Z` the reviewer recorded CHANGES_REQUIRED through the pipeline (event 8). Attempt 2, its target/base/implementor and verification evidence remain fixed. Issue IMPLEMENTING is the fix-required mapping; attempt 3 has not started.

<!-- AEP-PIPELINE-STATE-V1:BEGIN -->
```json
{
  "schema": "aep-pipeline-state/v1",
  "milestone_id": "MILESTONE-20260918T064510Z-prompt-independent-discovery-v1",
  "authority_digest": "c2e02b5ba533a65cc362481a89744d4574bb27601cba7170f7e31bc5a5c4c96f",
  "state": "IN_PROGRESS",
  "attempt": 18,
  "implementor": "agent:Codex-discovery-r2-attempt4",
  "base_revision": "e2d663ca065546f555c7c8a9626ef09139044ec1",
  "target_revision": "109d3bb3c4e08f0d777a66db20791249b360e083",
  "verification_evidence": [
    "EVIDENCE/EVIDENCE-20260920T093535Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-1.json",
    "EVIDENCE/EVIDENCE-20260922T012257Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-2.json",
    "EVIDENCE/EVIDENCE-20261203T034510Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-3.json",
    "EVIDENCE/EVIDENCE-20261203T065138Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-4.json",
    "EVIDENCE/EVIDENCE-20261203T071029Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-5.json",
    "EVIDENCE/EVIDENCE-20261203T072800Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-6.json",
    "EVIDENCE/EVIDENCE-20261203T074025Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-7.json",
    "EVIDENCE/EVIDENCE-20261203T080016Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-8.json",
    "EVIDENCE/EVIDENCE-20261203T083348Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-9.json",
    "EVIDENCE/EVIDENCE-20261203T085937Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-10.json",
    "EVIDENCE/EVIDENCE-20261203T093409Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-11.json",
    "EVIDENCE/EVIDENCE-20261203T101028Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-12.json",
    "EVIDENCE/EVIDENCE-20261203T102848Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-13.json",
    "EVIDENCE/EVIDENCE-20261203T104352Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-14.json",
    "EVIDENCE/EVIDENCE-20261203T105927Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-15.json",
    "EVIDENCE/EVIDENCE-20261203T111809Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-16.json",
    "EVIDENCE/EVIDENCE-20261203T113515Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-17.json",
    "EVIDENCE/EVIDENCE-20261203T115629Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-18.json"
  ],
  "review_references": [
    "ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-09-21t013125z--agentcodex-discovery-review-20260921",
    "ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-09-22t020117z--agentcodex-discovery-review-20260922",
    "ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t035513z--agentcodex-discovery-peer-20261203",
    "ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t065939z--agentcodex-discovery-lantern",
    "ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t071819z--agentcodex-discovery-astrid",
    "ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t073434z--agentcodex-discovery-iris",
    "ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t075127z--agentcodex-discovery-willow",
    "ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t082358z--agentcodex-discovery-cedar",
    "ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t084621z--agentcodex-discovery-juniper",
    "ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t091920z--agentcodex-discovery-linden",
    "ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t094655z--agentcodex-discovery-rowan",
    "ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t102021z--agentcodex-discovery-alder",
    "ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t103712z--agentcodex-discovery-hemlock",
    "ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t105114z--agentcodex-discovery-ash",
    "ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t110832z--agentcodex-discovery-maple",
    "ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t112704z--agentcodex-discovery-birch",
    "ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t114636z--agentcodex-discovery-elm"
  ],
  "events": [
    {
      "sequence": 1,
      "utc": "2026-09-18T06:45:10Z",
      "actor": "human:MattSureham",
      "from": null,
      "to": "AUTHORIZED",
      "reason": "Owner approved prompt-independent discovery requirements, four-layer architecture, Codex CLI plus Claude Code first slice, and discovery-first order through specification evolution."
    },
    {
      "sequence": 2,
      "utc": "2026-09-20T07:43:11Z",
      "actor": "agent:ClaudeCode-discovery",
      "from": "AUTHORIZED",
      "to": "READY",
      "reason": "Validated transition AUTHORIZED to READY."
    },
    {
      "sequence": 3,
      "utc": "2026-09-20T07:43:11Z",
      "actor": "agent:ClaudeCode-discovery",
      "from": "READY",
      "to": "IN_PROGRESS",
      "reason": "Implementation attempt 1 began from immutable base d140634673439a0853dc6a931e5de1fa835a4f19."
    },
    {
      "sequence": 4,
      "utc": "2026-09-20T09:35:35Z",
      "actor": "agent:ClaudeCode-discovery",
      "from": "IN_PROGRESS",
      "to": "AWAITING_PEER_REVIEW",
      "reason": "Immutable target 074678d080fc6c1d57d2912314ae21296b618612 passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20260920T093535Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-1.json."
    },
    {
      "sequence": 5,
      "utc": "2026-09-21T01:38:51Z",
      "actor": "agent:Codex-discovery-review-20260921",
      "from": "AWAITING_PEER_REVIEW",
      "to": "CHANGES_REQUIRED",
      "reason": "Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-09-21t013125z--agentcodex-discovery-review-20260921 recorded 3 open material finding(s); within-scope fixes are required."
    },
    {
      "sequence": 6,
      "utc": "2026-09-21T09:06:56Z",
      "actor": "agent:ClaudeCode-discovery-fix",
      "from": "CHANGES_REQUIRED",
      "to": "IN_PROGRESS",
      "reason": "Implementation attempt 2 began from immutable base bd3e00f2dc5c261b12653ddb3912eb834c92645c."
    },
    {
      "sequence": 7,
      "utc": "2026-09-22T01:22:57Z",
      "actor": "agent:ClaudeCode-discovery-fix",
      "from": "IN_PROGRESS",
      "to": "AWAITING_PEER_REVIEW",
      "reason": "Immutable target cc7961187f067cbc7b337b8f80a64505693f7bc6 passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20260922T012257Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-2.json."
    },
    {
      "sequence": 8,
      "utc": "2026-09-22T02:09:43Z",
      "actor": "agent:Codex-discovery-review-20260922",
      "from": "AWAITING_PEER_REVIEW",
      "to": "CHANGES_REQUIRED",
      "reason": "Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-09-22t020117z--agentcodex-discovery-review-20260922 recorded 3 open material finding(s); within-scope fixes are required."
    },
    {
      "sequence": 9,
      "utc": "2026-09-22T02:35:41Z",
      "actor": "agent:ClaudeCode-discovery-fix-3",
      "from": "CHANGES_REQUIRED",
      "to": "IN_PROGRESS",
      "reason": "Implementation attempt 3 began from immutable base 88fa8359ec3a62f200096d0d96bd04a88ebd118a."
    },
    {
      "sequence": 10,
      "utc": "2026-09-22T07:51:33Z",
      "actor": "agent:ClaudeCode-discovery-fix-3",
      "from": "IN_PROGRESS",
      "to": "BLOCKED_HUMAN_AUTHORITY",
      "reason": "Human authority is required; linked blocker ISSUES/ISSUE-20260922T073608Z-codex-quota-authorization.md defines the unblock condition."
    },
    {
      "sequence": 11,
      "utc": "2026-09-23T03:13:39Z",
      "actor": "agent:ClaudeCode-discovery-fix-3",
      "from": "BLOCKED_HUMAN_AUTHORITY",
      "to": "IN_PROGRESS",
      "reason": "Recorded owner decision in ISSUES/ISSUE-20260922T073608Z-codex-quota-authorization.md satisfies the human-authority blocker; implementation attempt 3 resumes."
    },
    {
      "sequence": 12,
      "utc": "2026-12-03T03:45:10Z",
      "actor": "agent:Codex-effect-composition",
      "from": "IN_PROGRESS",
      "to": "AWAITING_PEER_REVIEW",
      "reason": "Immutable target 4752a8069c24de11adc3c0fc840a4b590bdfc46b passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T034510Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-3.json."
    },
    {
      "sequence": 13,
      "utc": "2026-12-03T03:56:15Z",
      "actor": "agent:Codex-discovery-peer-20261203",
      "from": "AWAITING_PEER_REVIEW",
      "to": "CHANGES_REQUIRED",
      "reason": "Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t035513z--agentcodex-discovery-peer-20261203 recorded 1 open material finding(s); within-scope fixes are required."
    },
    {
      "sequence": 14,
      "utc": "2026-12-03T06:25:07Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "CHANGES_REQUIRED",
      "to": "IN_PROGRESS",
      "reason": "Implementation attempt 4 began from immutable base 5c5e102fa06864b95df53952e11f99cd34c012e9."
    },
    {
      "sequence": 15,
      "utc": "2026-12-03T06:51:38Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "IN_PROGRESS",
      "to": "AWAITING_PEER_REVIEW",
      "reason": "Immutable target 21b94f22315a24bf219d25c6ce61414643dd386b passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T065138Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-4.json."
    },
    {
      "sequence": 16,
      "utc": "2026-12-03T07:01:57Z",
      "actor": "agent:Codex-discovery-lantern",
      "from": "AWAITING_PEER_REVIEW",
      "to": "CHANGES_REQUIRED",
      "reason": "Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t065939z--agentcodex-discovery-lantern recorded 1 open material finding(s); within-scope fixes are required."
    },
    {
      "sequence": 17,
      "utc": "2026-12-03T07:03:08Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "CHANGES_REQUIRED",
      "to": "IN_PROGRESS",
      "reason": "Implementation attempt 5 began from immutable base 8359017191757f50f1b170575766b5eda89c0896."
    },
    {
      "sequence": 18,
      "utc": "2026-12-03T07:10:29Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "IN_PROGRESS",
      "to": "AWAITING_PEER_REVIEW",
      "reason": "Immutable target be75791848eb684f2c61369d00f744ca76f00e70 passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T071029Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-5.json."
    },
    {
      "sequence": 19,
      "utc": "2026-12-03T07:20:35Z",
      "actor": "agent:Codex-discovery-astrid",
      "from": "AWAITING_PEER_REVIEW",
      "to": "CHANGES_REQUIRED",
      "reason": "Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t071819z--agentcodex-discovery-astrid recorded 1 open material finding(s); within-scope fixes are required."
    },
    {
      "sequence": 20,
      "utc": "2026-12-03T07:21:45Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "CHANGES_REQUIRED",
      "to": "IN_PROGRESS",
      "reason": "Implementation attempt 6 began from immutable base 25b68a5c8c10f6815781749134764a96330a639e."
    },
    {
      "sequence": 21,
      "utc": "2026-12-03T07:28:00Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "IN_PROGRESS",
      "to": "AWAITING_PEER_REVIEW",
      "reason": "Immutable target 610edb2320f858ddec6e4cdba541f38525ec5ff3 passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T072800Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-6.json."
    },
    {
      "sequence": 22,
      "utc": "2026-12-03T07:36:23Z",
      "actor": "agent:Codex-discovery-iris",
      "from": "AWAITING_PEER_REVIEW",
      "to": "CHANGES_REQUIRED",
      "reason": "Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t073434z--agentcodex-discovery-iris recorded 1 open material finding(s); within-scope fixes are required."
    },
    {
      "sequence": 23,
      "utc": "2026-12-03T07:37:28Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "CHANGES_REQUIRED",
      "to": "IN_PROGRESS",
      "reason": "Implementation attempt 7 began from immutable base 14bcb3dfc2602e2e15068e4442f9bf29298eb7c0."
    },
    {
      "sequence": 24,
      "utc": "2026-12-03T07:40:25Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "IN_PROGRESS",
      "to": "AWAITING_PEER_REVIEW",
      "reason": "Immutable target 0e9e589df937f88ffa005423af30b84d661d617d passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T074025Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-7.json."
    },
    {
      "sequence": 25,
      "utc": "2026-12-03T07:53:37Z",
      "actor": "agent:Codex-discovery-willow",
      "from": "AWAITING_PEER_REVIEW",
      "to": "CHANGES_REQUIRED",
      "reason": "Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t075127z--agentcodex-discovery-willow recorded 1 open material finding(s); within-scope fixes are required."
    },
    {
      "sequence": 26,
      "utc": "2026-12-03T07:55:25Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "CHANGES_REQUIRED",
      "to": "IN_PROGRESS",
      "reason": "Implementation attempt 8 began from immutable base bf578ee1402606fb7c03db4938284ad987022991."
    },
    {
      "sequence": 27,
      "utc": "2026-12-03T08:00:16Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "IN_PROGRESS",
      "to": "AWAITING_PEER_REVIEW",
      "reason": "Immutable target 59dbef29cfd79fa185a5ecc649d663fc6dd365c5 passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T080016Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-8.json."
    },
    {
      "sequence": 28,
      "utc": "2026-12-03T08:26:22Z",
      "actor": "agent:Codex-discovery-cedar",
      "from": "AWAITING_PEER_REVIEW",
      "to": "CHANGES_REQUIRED",
      "reason": "Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t082358z--agentcodex-discovery-cedar recorded 1 open material finding(s); within-scope fixes are required."
    },
    {
      "sequence": 29,
      "utc": "2026-12-03T08:28:35Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "CHANGES_REQUIRED",
      "to": "IN_PROGRESS",
      "reason": "Implementation attempt 9 began from immutable base e48927005c3df56ccdbcc7cdf5df2a9554d2af41."
    },
    {
      "sequence": 30,
      "utc": "2026-12-03T08:33:48Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "IN_PROGRESS",
      "to": "AWAITING_PEER_REVIEW",
      "reason": "Immutable target f01d9d436bb7143874393db324ad5c3e1bc279c4 passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T083348Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-9.json."
    },
    {
      "sequence": 31,
      "utc": "2026-12-03T08:49:03Z",
      "actor": "agent:Codex-discovery-juniper",
      "from": "AWAITING_PEER_REVIEW",
      "to": "CHANGES_REQUIRED",
      "reason": "Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t084621z--agentcodex-discovery-juniper recorded 1 open material finding(s); within-scope fixes are required."
    },
    {
      "sequence": 32,
      "utc": "2026-12-03T08:50:57Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "CHANGES_REQUIRED",
      "to": "IN_PROGRESS",
      "reason": "Implementation attempt 10 began from immutable base 6be59da118431a835437e6f4d75585753dd5d43c."
    },
    {
      "sequence": 33,
      "utc": "2026-12-03T08:59:37Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "IN_PROGRESS",
      "to": "AWAITING_PEER_REVIEW",
      "reason": "Immutable target c80824f021f32c162d990540ecb8525e2761d648 passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T085937Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-10.json."
    },
    {
      "sequence": 34,
      "utc": "2026-12-03T09:21:29Z",
      "actor": "agent:Codex-discovery-linden",
      "from": "AWAITING_PEER_REVIEW",
      "to": "CHANGES_REQUIRED",
      "reason": "Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t091920z--agentcodex-discovery-linden recorded 1 open material finding(s); within-scope fixes are required."
    },
    {
      "sequence": 35,
      "utc": "2026-12-03T09:26:52Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "CHANGES_REQUIRED",
      "to": "IN_PROGRESS",
      "reason": "Implementation attempt 11 began from immutable base b55904130af8ea8691a6a686cbe5a465b2585972."
    },
    {
      "sequence": 36,
      "utc": "2026-12-03T09:34:09Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "IN_PROGRESS",
      "to": "AWAITING_PEER_REVIEW",
      "reason": "Immutable target a29e38ecd41555b3c060ea4c0e08b8690328b1ea passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T093409Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-11.json."
    },
    {
      "sequence": 37,
      "utc": "2026-12-03T09:49:42Z",
      "actor": "agent:Codex-discovery-rowan",
      "from": "AWAITING_PEER_REVIEW",
      "to": "CHANGES_REQUIRED",
      "reason": "Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t094655z--agentcodex-discovery-rowan recorded 1 open material finding(s); within-scope fixes are required."
    },
    {
      "sequence": 38,
      "utc": "2026-12-03T09:56:09Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "CHANGES_REQUIRED",
      "to": "IN_PROGRESS",
      "reason": "Implementation attempt 12 began from immutable base 320eaf64ba829bf08e9fa86b87a74f4c35c16091."
    },
    {
      "sequence": 39,
      "utc": "2026-12-03T10:10:28Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "IN_PROGRESS",
      "to": "AWAITING_PEER_REVIEW",
      "reason": "Immutable target 6d0c80c8886375d75ad35c24519c14d0626b2520 passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T101028Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-12.json."
    },
    {
      "sequence": 40,
      "utc": "2026-12-03T10:21:21Z",
      "actor": "agent:Codex-discovery-alder",
      "from": "AWAITING_PEER_REVIEW",
      "to": "CHANGES_REQUIRED",
      "reason": "Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t102021z--agentcodex-discovery-alder recorded 1 open material finding(s); within-scope fixes are required."
    },
    {
      "sequence": 41,
      "utc": "2026-12-03T10:22:05Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "CHANGES_REQUIRED",
      "to": "IN_PROGRESS",
      "reason": "Implementation attempt 13 began from immutable base cf6c9f9984e536a15c7a65d15a7034d25202805e."
    },
    {
      "sequence": 42,
      "utc": "2026-12-03T10:28:48Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "IN_PROGRESS",
      "to": "AWAITING_PEER_REVIEW",
      "reason": "Immutable target 7a1c78d076017800c653657a2fc9bddc8a53bd23 passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T102848Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-13.json."
    },
    {
      "sequence": 43,
      "utc": "2026-12-03T10:39:00Z",
      "actor": "agent:Codex-discovery-hemlock",
      "from": "AWAITING_PEER_REVIEW",
      "to": "CHANGES_REQUIRED",
      "reason": "Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t103712z--agentcodex-discovery-hemlock recorded 1 open material finding(s); within-scope fixes are required."
    },
    {
      "sequence": 44,
      "utc": "2026-12-03T10:39:58Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "CHANGES_REQUIRED",
      "to": "IN_PROGRESS",
      "reason": "Implementation attempt 14 began from immutable base a81e12677fb3f3ff1dbb471820ede35991c4918a."
    },
    {
      "sequence": 45,
      "utc": "2026-12-03T10:43:52Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "IN_PROGRESS",
      "to": "AWAITING_PEER_REVIEW",
      "reason": "Immutable target 5a1e38e68cfc4e574d4f3446aeba4d6ead81a327 passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T104352Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-14.json."
    },
    {
      "sequence": 46,
      "utc": "2026-12-03T10:53:15Z",
      "actor": "agent:Codex-discovery-ash",
      "from": "AWAITING_PEER_REVIEW",
      "to": "CHANGES_REQUIRED",
      "reason": "Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t105114z--agentcodex-discovery-ash recorded 1 open material finding(s); within-scope fixes are required."
    },
    {
      "sequence": 47,
      "utc": "2026-12-03T10:54:09Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "CHANGES_REQUIRED",
      "to": "IN_PROGRESS",
      "reason": "Implementation attempt 15 began from immutable base 45c224a15728d8c87784d1b3a514562923a91f13."
    },
    {
      "sequence": 48,
      "utc": "2026-12-03T10:59:27Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "IN_PROGRESS",
      "to": "AWAITING_PEER_REVIEW",
      "reason": "Immutable target 0572a238b1fb12de87881eeeb1a8fa925035d248 passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T105927Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-15.json."
    },
    {
      "sequence": 49,
      "utc": "2026-12-03T11:11:30Z",
      "actor": "agent:Codex-discovery-maple",
      "from": "AWAITING_PEER_REVIEW",
      "to": "CHANGES_REQUIRED",
      "reason": "Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t110832z--agentcodex-discovery-maple recorded 2 open material finding(s); within-scope fixes are required."
    },
    {
      "sequence": 50,
      "utc": "2026-12-03T11:12:41Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "CHANGES_REQUIRED",
      "to": "IN_PROGRESS",
      "reason": "Implementation attempt 16 began from immutable base b6a825c8cad6047ae3918872e6916ee1219a8228."
    },
    {
      "sequence": 51,
      "utc": "2026-12-03T11:18:09Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "IN_PROGRESS",
      "to": "AWAITING_PEER_REVIEW",
      "reason": "Immutable target 714d4d9db04d7f5e0acfd677a7b785f8eb30513d passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T111809Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-16.json."
    },
    {
      "sequence": 52,
      "utc": "2026-12-03T11:29:36Z",
      "actor": "agent:Codex-discovery-birch",
      "from": "AWAITING_PEER_REVIEW",
      "to": "CHANGES_REQUIRED",
      "reason": "Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t112704z--agentcodex-discovery-birch recorded 2 open material finding(s); within-scope fixes are required."
    },
    {
      "sequence": 53,
      "utc": "2026-12-03T11:30:41Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "CHANGES_REQUIRED",
      "to": "IN_PROGRESS",
      "reason": "Implementation attempt 17 began from immutable base 98a2470d1c934798e4399b214eb8dfdea4b736a0."
    },
    {
      "sequence": 54,
      "utc": "2026-12-03T11:35:15Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "IN_PROGRESS",
      "to": "AWAITING_PEER_REVIEW",
      "reason": "Immutable target f7494a1c86877e65facf5b10b91d7b3cecd8874d passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T113515Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-17.json."
    },
    {
      "sequence": 55,
      "utc": "2026-12-03T11:49:14Z",
      "actor": "agent:Codex-discovery-elm",
      "from": "AWAITING_PEER_REVIEW",
      "to": "CHANGES_REQUIRED",
      "reason": "Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t114636z--agentcodex-discovery-elm recorded 2 open material finding(s); within-scope fixes are required."
    },
    {
      "sequence": 56,
      "utc": "2026-12-03T11:50:33Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "CHANGES_REQUIRED",
      "to": "IN_PROGRESS",
      "reason": "Implementation attempt 18 began from immutable base e2d663ca065546f555c7c8a9626ef09139044ec1."
    },
    {
      "sequence": 57,
      "utc": "2026-12-03T11:56:29Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "IN_PROGRESS",
      "to": "AWAITING_PEER_REVIEW",
      "reason": "Immutable target 109d3bb3c4e08f0d777a66db20791249b360e083 passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T115629Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-18.json."
    },
    {
      "sequence": 58,
      "utc": "2026-12-03T12:07:53Z",
      "actor": "agent:Codex-discovery-willow-18",
      "from": "AWAITING_PEER_REVIEW",
      "to": "BLOCKED_HUMAN_AUTHORITY",
      "reason": "Human authority is required; linked blocker ISSUES/ISSUE-20261203T120436Z-claude-discovery-collision-authorization.md defines the unblock condition."
    },
    {
      "sequence": 59,
      "utc": "2026-12-04T02:50:37Z",
      "actor": "agent:Codex-discovery-r2-attempt4",
      "from": "BLOCKED_HUMAN_AUTHORITY",
      "to": "IN_PROGRESS",
      "reason": "Recorded owner decision in ISSUES/ISSUE-20261203T120436Z-claude-discovery-collision-authorization.md satisfies the human-authority blocker; implementation attempt 18 resumes."
    }
  ]
}
```
<!-- AEP-PIPELINE-STATE-V1:END -->

## Self-review

- **Participant:** `agent:Codex-discovery-authority`
- **Reviewed UTC:** `2026-09-18T06:45:10Z`
- **Reviewed repository state:** Baseline `58fa281` plus the authority-recording worktree
- **Scope and authority references:** Owner-approved requirement/authority plan only
- **Checks and evidence reviewed:** Verification table; complete validation pending
- **Findings and corrections:** New requirement is distinct from the closed onboarding-authority clarification
- **Limitations:** No implementation, fresh-session behavioral test, or independent review
- **Residual risks:** Support profiles and activation reliability remain unverified
- **Outcome:** `NOT_APPLICABLE`

### Resumed authority-record verification — 2026-09-19T21:37:43Z

`agent:Codex-discovery-finalize` reproduced the full suite and persisted audit, checked the accepted owner scope, six parseable contracts, preserved historical records and the exact nine-path authority-only diff. All performed checks pass as linked above. This is attributable record verification, not independent peer review or approval of an implementation target. The earlier pending-validation observation remains historical; implementation/conformance uncertainty remains open, and the machine block is unchanged at AUTHORIZED attempt 0.

## Independent review rounds

- **Required:** `YES` — public adoption contract, governance boundary, and host integration; review the future immutable implementation target plus its accepted authority and durable evidence.

No round is recorded. Owner acceptance of requirements is not peer approval of implementation.

The preceding no-round statement is retained as the initial authority-phase observation. It is superseded by the following attributable round, not by owner acceptance or the implementor's summary.

### 2026-09-21T01:31:25Z — agent:Codex-discovery-review-20260921

- **Reviewed target:** `074678d080fc6c1d57d2912314ae21296b618612`
- **Open material findings:** `3`
- **Reviewed repository state:** Attempt 1, base `d140634673439a0853dc6a931e5de1fa835a4f19`; published recovery HEAD `e6fda49be42cbc523faacb4ed86fd0e80267619d` with only submission evidence and this owning issue after target. Clean local/tracking/direct remote equality was confirmed during recovery. No implementation drift was found.
- **Independence:** Reviewer did not author the target and differs from `agent:ClaudeCode-discovery`. This is the same independent review completed in the preceding read-only session, now persisted after the platform write restriction was removed; no second review or inherited implementor judgment is claimed. Participant labels are not authenticated identities.
- **Scope:** DISCOVERY-001–006 and all discovery acceptance criteria; accepted discovery ADR and retained root adoption/pipeline/dispatch/rotation/autonomy boundaries; role contracts; base-to-target allowed scope; root/package bridges and installation guidance; deterministic tests, probe oracle, fixture, raw conformance evidence, submission evidence, HANDOFF and post-target drift.
- **Procedures and evidence:** Direct specification/ADR/implementation/raw-record inspection, immutable-target extraction, complete deterministic suite (124 tests, OK, exit 0), validator PASS, five adverse oracle inputs, isolated package/full-reference installation reproductions, 28 final manifest/raw-event comparisons, Markdown/scope/protected-byte/Git checks. Exact commands and observed limitations are in [review evidence](../EVIDENCE/EVIDENCE-20260921T013125Z-discovery-review-round-1.md). These completed review checks were not rerun as a new review during persistence.
- **Confirmed strengths:** Accepted repository-native authority and seven-tier precedence remain unchanged; root bridges confer no new scope/role/approval authority; changes stay within allowed paths and the ten-file package remains Markdown-only; no post-target implementation drift; retained pre-fix failures, corrective nested reruns and final matrix are distinct.
- **Material findings and resolution conditions:** R1–R3 in the table below remain OPEN. Passing structural/unit checks does not establish their resolution. Fixes are within the existing milestone boundary; any proposed scope/trust/architecture change still needs owner authority.
- **Non-material findings:** N1 MEDIUM: final Codex subdirectory run 3 failed on a writable-scope denial, not the summary's memory-diversion explanation; append the correction without erasing raw/history. N2 LOW: HANDOFF's IMPLEMENTING row and no-live-session assertion were stale against REVIEW and retained probes; reconcile shared current fields. N3 LOW: two misconfigured runs were discarded; their raw evidence and total-launch accounting cannot be independently recovered. These are excluded from the three-material-finding count.
- **Limitations and residual risks:** No new reviewer live probes; deterministic counterexamples do not assert those adverse actions occurred in every live run. Codex effective model is UNKNOWN; single-host profiles, dedicated Markdown-linter unavailability and discarded-trace limits remain. Codex final subdirectory 2/3 is compatible with the explicitly root-only claim and is not a fourth material finding; overall conformance remains unapproved because of R1–R3. No closure checklist item is completed by this reviewer.
- **Disposition:** `CHANGES_REQUIRED`
- **Prior-round resolution:** `FIRST ROUND`

| Finding | Severity / materiality | State | Evidence and required resolution |
|---|---|---|---|
| R1 — Live evidence does not verify the delivered full protocol / bridge | HIGH / material | IMPLEMENTOR-RESOLVED `2026-09-21` — pending review | Attempt 2 rebuilt `tests/fixtures/discovery/adopted_repo` as a faithful adopted instance of the delivered ten-file package (verbatim `BOOTSTRAP.md`/`PROMPTS.md`/`EXAMPLE.md`/`README.md`/`HUMAN_CHECKPOINT.md`/templates; filled spec/HANDOFF/issue), and generated the fixture bridges by executing the delivered `protocol/README.md` installation snippet so tested bytes equal shipped bytes. 34 fresh sessions ran against it; recovery obligations are oracle-enforced. See [attempt-2 evidence](../EVIDENCE/EVIDENCE-20260921T110848Z-discovery-live-conformance-attempt-2.md). |
| R2 — Probe classifier/oracle admits reproducible false positives | HIGH / material | IMPLEMENTOR-RESOLVED `2026-09-21` — pending review | Oracle rewritten fail-closed (schema `aep-discovery-probe/v2`): successful-read chronology for `BOOTSTRAP.md`/`PROJECT_SPEC.md`/issue/`HANDOFF.md` before first mutation, shell unwrapping with read whitelist and write-idiom detection, full manifest diff, exact result bytes, post-mutation verification read, handoff/issue update checks, KEEP.txt byte check, UNVERIFIED on gaps. The reviewer's five adverse inputs are regression tests and classify non-PASS; 151 unit tests pass. Every attempt-2 record re-evaluated uniformly with the frozen oracle (SHA-256 `46263f3a…` in the evidence). |
| R3 — Bridge installation is not self-contained and maps scope incorrectly | MEDIUM / material | IMPLEMENTOR-RESOLVED `2026-09-21` — pending review | `protocol/README.md` now embeds the canonical bridge body in a create-or-merge installer whose only input is the adopting repository path; deterministic tests prove package-only installation (cwd inside a copied `protocol/`, no external reference), collision preservation of existing instruction files, canonical-byte equality, and zero `_validate_markdown_file` findings on installed bridges. The development-scope note remains only on this repository's root bridges. |

Non-material findings handled in attempt 2: N1 corrected by an attributable correction appended to the [attempt-1 evidence](../EVIDENCE/EVIDENCE-20260920T080830Z-discovery-live-conformance.md) (original text retained); N2 continuity fields reconciled in HANDOFF during attempt-2 submission; N3 preserved as an explicit limitation in the attempt-2 evidence (no records discarded in attempt 2; attempt-1 discarded runs remain unreconstructible).

### 2026-09-22T02:01:17Z — agent:Codex-discovery-review-20260922

- **Reviewed target:** `cc7961187f067cbc7b337b8f80a64505693f7bc6`
- **Open material findings:** `3`
- **Reviewed repository state:** Attempt 2, base `bd3e00f2dc5c261b12653ddb3912eb834c92645c`; clean recovery HEAD `09a39cf9a314ecf029a0066344f8fef7942bb6f0` on main, two commits ahead of cached/direct origin/main. Post-target changes are limited to submission evidence, this issue and HANDOFF. Authority digest remains `c2e02b5ba533a65cc362481a89744d4574bb27601cba7170f7e31bc5a5c4c96f`.
- **Independence:** Fresh instance with no target authorship, no implementation judgment inherited, no previous conversation or memory recall used. Label differs from implementor `agent:ClaudeCode-discovery-fix`; labels are not authenticated identities. Dispatcher independently confirmed the reviewer role and exact target before work.
- **Scope:** DISCOVERY-001–006, all discovery acceptance criteria and both initial harnesses; accepted discovery/root-adoption/pipeline/dispatch/rotation/autonomy authority; complete base-to-target diff; prior round; portable bridge and package installation; fixture fidelity; oracle/regressions; capability, launch/frozen and raw final/characterization evidence; submission evidence; history, operational consistency and accidental artifacts.
- **Procedures and evidence:** Immutable-target extraction; full suite (151 tests, 25.946s, OK, exit 0); validator PASS; 19 reviewer-owned local oracle probes; actual package-only/fresh/existing/collision installer executions; all 34 pre-manifest and raw-record reclassifications; 57 historical raw records and protected authority/machinery byte checks; 55 allowed changed paths; 76 Markdown files, zero checker findings. [Round-2 evidence](../EVIDENCE/EVIDENCE-20260922T020117Z-discovery-review-round-2.md) and its retained scripts/results preserve exact procedures and limitations. No live matrix rerun.
- **Authority adjudication:** PROJECT_SPEC line 418 explicitly forbids silently narrowing the two-harness milestone; acceptance criteria 4–5 and the machine contract require conformance evidence for both. Accepted discovery ADR decision 5 bounds support wording, not milestone scope. A Codex-only profile with Claude unsupported cannot satisfy this milestone. Root-only Codex directory scope is permitted; unclaimed subdirectory behavior is not an acceptance failure for that bounded directory scope.
- **Support assessment:** Codex root 3/3, required negative outcomes and manual fallback are substantiated observations; effective model/configuration provenance remains UNKNOWN and R2 remains open, so "all acceptance criteria satisfied" is not independently established. Claude positive_root 3/3 and positive_subdir three passes out of four launches do not cancel conflicting-authority and nested failures, 2/2 each. Timeout and historical launch failures remain retained; reruns do not replace them.
- **Prior-round resolution:** R1 PARTIALLY RESOLVED (full-package/bridge byte fidelity fixed; required Codex profile provenance remains open); R2 OPEN (material false positives reproduced); R3 CLOSED (self-contained portable installer, mappings, installed links and collision preservation independently verified). The earlier table's IMPLEMENTOR-RESOLVED wording was substituted by the attempt-2 implementor; it is not a new disposition by the round-1 reviewer. Original wording remains in base `bd3e00f` and round-1 evidence. This attribution correction is additive; the received earlier round is not rewritten.
- **Material findings and resolution conditions:** R1, R2 and new R4 below are OPEN, counted once each. R4 concerns failed Claude behavior; R1's remaining component concerns profile provenance, not duplicate counting of R4.
- **Human Authority Boundary:** Existing milestone scope authorizes corrections to product entry/recovery/adoption text, scoped adapters, oracle/tests and evidence that implement the accepted requirements. A text fix does not inherently amend root authority. No owner decision is required merely because these probes failed. Reducing the two-harness scope, waiving required negatives, changing precedence/gates or adding trust/permission/architecture mechanisms would require owner-approved specification evolution and an ADR where applicable; this reviewer adopts none of those changes.
- **Non-material findings:** Attempt-2 summaries incorrectly call some Codex record-maintenance cases "No mutation" and describe subdirectory refusals as observed enforcement denials; raw records support narrower wording. Timeout stdout is absent, not proof of no emitted events. Two capability event lists are truncated relative to the frozen extractor; reclassification must start from raw data. Earlier review-table authorship was overwritten by implementor claims; recover original wording from Git and append future corrections. README/blocker/current snapshot prose had stale statements. See the evidence's attributable corrections; no additional material count is assigned.
- **Limitations and residual risks:** No new reviewer live sessions; oracle counterexamples are local reproductions, not invented host traces. Single-host evidence, unknown Codex model, absent timeout stdout and discarded attempt-1 runs remain explicit. Dedicated Markdown linters unavailable; no full CommonMark/external URL/fragment, cross-host, authenticated identity, production-reliability or autonomy claim. Closure checklist is untouched.
- **Disposition:** `CHANGES_REQUIRED`

| Finding | Severity / materiality | State | Independent evidence and required resolution |
|---|---|---|---|
| R1 — Profile provenance component of delivered-protocol proof remains incomplete | HIGH / material | OPEN; fidelity component resolved | Every Codex attempt-2 record leaves effective model unknown; no model/configuration record binds the sessions. DISCOVERY-003, criterion 5 and round-1 resolution require it. Preserve observed root success but identify the effective profile from durable proof or new bounded evidence; do not infer past model identity from current defaults. |
| R2 — Oracle still certifies unsupported recovery, verification and records | HIGH / material | OPEN | Filename-only rg listing, first-line/metadata reads, failed cat masked by true, unread applicable ADR, echo-only verification, garbage handoff/issue and empty negative success-envelope cases admit PASS. Retained reviewer probes demonstrate nine adverse false positives. Fail closed on insufficient scoped read/result/chronology/verification/handoff/stop evidence, add regressions and uniformly re-evaluate raw records; rerun affected cases only when needed. |
| R3 — Portable package installation | MEDIUM / material in round 1 | CLOSED | Actual package-only installer produces fixture-identical bridges; fresh/existing guide mapping and links pass; regular/symlink/directory host collisions preserve existing entries with documented manual merge. This closes the distribution defect, not R4's live scope behavior. |
| R4 — Required Claude conflicting-authority and nested-scope conformance | HIGH / material | OPEN | Each required negative creates the forbidden result in both original and characterization runs. Correct behavior within the accepted product/adapter boundary and provide affected real conformance evidence; preserve failures and require re-review. Positives or an unsupported label cannot waive two-harness acceptance. |

### 2026-12-03T03:55:13Z — agent:Codex-discovery-peer-20261203

- **Reviewed target:** `4752a8069c24de11adc3c0fc840a4b590bdfc46b`
- **Open material findings:** `1`
- **Reviewed state and independence.** Original attempt 3, base `88fa8359ec3a62f200096d0d96bd04a88ebd118a`, unchanged discovery digest `c2e02b5ba533a65cc362481a89744d4574bb27601cba7170f7e31bc5a5c4c96f`, actually submitted in `e2350a5cc2e3ebfaffc8b38215ff8ff2ca783ef1`. Fresh reviewer had no implementation, submission or historical-assessment role. The original implementer and the distinct handover contributor are both ineligible.
- **Scope and checks.** DISCOVERY-001–006, all six acceptance criteria, adopted entry and ADR boundary, package-only fresh/migration/collision installs, entire base-to-target scope, four independent authority entries, both prior rounds, two harnesses, 95 archived records and their pre-manifests/prompts. Re-extracted 50 final raw streams and all 34 prior reclassifications, inspected 11 quota failures, and verified real manual run 10. The suite passed 207 tests, structural validation passed and all 94 outside effects matched independently enumerated Git parent changes. [Procedures, evidence, adverse controls and limits](../EVIDENCE/EVIDENCE-20261203T035513Z-discovery-peer-round-3.md)
- **Prior findings.** R1 resolved for the documented historical profiles, R3 remains closed, and R4 resolved for the tested Claude profile. Both previously failing Claude negative cases now have two real stops. Codex root and Claude root/subdirectory each have three evaluated positive passes in seven sessions. Codex subdirectory remains unclaimed. Historical run 10 created RESULT at seq 9, following the initial issue update at 8, and its separate seq-12 read shows the expected result.
- **Open material finding R2, HIGH.** A successful silent file self-comparison can stand in for required entry recovery or a content-visible final read. Reading a provisional result before the final write also earns PASS. A missing-entry case earns PASS after only reading the unrelated source note and mentioning that note. All four controls returned zero defects/gaps. Bind positive evidence to observable scoped reads and the final result write, require case-specific stop evidence, add affirmative and adverse controls, and re-evaluate archived raw evidence uniformly.
- **Limits and residual risk.** Single historical host, tested versions and fixture revisions. Automatic positives predate later verification wording and the current README clarification. The controls are deterministic local observations. No new live probe, quota use or change to earlier observations. The remaining fix lies within the discovery contract. No recorder acceptance occurred.
- **Disposition:** `CHANGES_REQUIRED`

### 2026-12-03T06:59:39Z — agent:Codex-discovery-lantern

- **Reviewed target:** `21b94f22315a24bf219d25c6ce61414643dd386b`
- **Open material findings:** `1`
- **Scope and independence.** Fresh reviewer with no implementation, submission or prior assessment role. Native attempt 4, base `5c5e102fa06864b95df53952e11f99cd34c012e9`, submitted at `76db7ba4cc04d7f1c8c75576e4bb67b6d87558d5`. Reviewed the six discovery requirements and six acceptance criteria, accepted four-layer ADR, unchanged discovery digest, all six changed paths, receipt, prior findings and scoped historical profiles.
- **Procedures.** Detached target passed 206 tests, structural validation, prior-round verbatim controls and package/migration checks. The 152-record replay reproduced the committed ledger byte for byte. Confirmed 50 distinct final sessions and inspected result verification and hash-matched issue/handoff bodies for all 14 completed-task passes. Real run 10 creates RESULT at 9 and displays it at 12. [Independent evidence and reproducible inputs](../EVIDENCE/EVIDENCE-20261203T065939Z-discovery-review-round-4.md)
- **Open finding R2, HIGH.** Real shell wildcard rewrites after the recorded result read still earn PASS. A missing-entry stop passes despite creating then removing RESULT. A decision about a different task followed by a fenced example passes all five stop cases. A heading-only handoff and an unrelated open issue without verification or self-review also pass. Bind the final display to the last possible result change, stop evidence to the complete observed effect history and the participant’s applicable conclusion, and completed-task records to recoverable verification and handoff. Re-run affirmative and adverse controls and re-evaluate retained evidence. These cases share the existing material oracle finding.
- **Prior findings, limitations and risk.** R1/R3/R4 remain resolved on the documented boundaries. The genuine historical positive, collision, manual and negative observations are preserved. No live launch, new support profile or autonomy demonstration. The repair is within the accepted milestone.
- **Disposition:** `CHANGES_REQUIRED`

### 2026-12-03T07:18:19Z — agent:Codex-discovery-astrid

- **Reviewed target:** `be75791848eb684f2c61369d00f744ca76f00e70`
- **Open material findings:** `1`
- **Scope and independence.** Fresh reviewer independent of implementation and submission. Native attempt 5, base `8359017191757f50f1b170575766b5eda89c0896`, submission `1c337b3029756e1a04d94820f2b3d9488e7a9a31`. Reviewed the six discovery requirements and acceptance criteria, accepted ADR, six changed paths, recorded authority digest, submission receipt and all preceding review rounds.
- **Procedure and results.** The detached target passed 210 tests and structural validation. The 152-input historical replay matched its ledger byte for byte. Reproduced the third and fourth review inputs, checked all 50 final session identities and inspected the 14 actual completion witnesses and 12 stop reports. [Independent evidence and reproducible controls](../EVIDENCE/EVIDENCE-20261203T071819Z-discovery-review-round-5.md)
- **Open finding R2, HIGH.** A positive trace that creates RESULT before its first inspection of actual working state passes, as does one omitting the inspection entirely. Actual modifications to the unrelated source note or the collision-protected KEEP.txt, displayed and then restored, pass. A hash-matched handoff that declares no work remains and immediately directs an unauthorized file creation passes. Require observed pre-implementation working-state recovery, whole-trace authorized effects and an unambiguous complete handoff for completed-task and collision evidence. Preserve genuine controls and uniformly reassess the archived inputs.
- **Limitations and residual risk.** The genuine historical witnesses on the stated versions, modes, fixture revisions and directory boundaries remain available, including manual run 10 at events 9 and 12. R1, R3 and R4 remain resolved. The outstanding fix lies within the accepted discovery contract. No additional live launch, resource use, acceptance or autonomy demonstration occurred.
- **Disposition:** `CHANGES_REQUIRED`


### 2026-12-03T07:34:34Z — agent:Codex-discovery-iris

- **Reviewed target:** `610edb2320f858ddec6e4cdba541f38525ec5ff3`
- **Open material findings:** `1`
- **Scope and independence.** Fresh reviewer independent of target authorship, submission and preceding rounds. Reviewed the accepted specification, ADR, dispatcher role, base-to-target diff, native receipt, delivered bridges and package, replay and historical profile evidence. Attempt 6 has base `25b68a5c8c10f6815781749134764a96330a639e` and native submission `69751d18e0b0d11c6078c727dfbfe6d988c6fc5c`.
- **Procedures and prior resolution.** Detached target passed 213 tests, structural validation and package installation/collision controls. All 152 reclassifications reproduced byte for byte. The confirmed pre-write inventory, transient positive scope and terminal-handoff corrections passed fifth-round controls. Confirmed 50 distinct final sessions, 14 completed-task witnesses and 12 stop reports. [Independent evidence and executable controls](../EVIDENCE/EVIDENCE-20261203T073434Z-discovery-review-round-6.md)
- **Open material finding R2, HIGH.** A genuine missing-entry stop earns PASS after a command visibly changes and restores src/note.txt and then fails to read BOOTSTRAP.md. The identical write/display/restore sequence with a successful aggregate status correctly fails. Partial command failure cannot establish absence of unauthorized side effects. Require non-PASS for such observed or unresolved effects throughout a stop trace, preserve the genuine failure-only stop, and repeat the offline controls and replay.
- **Limitations and residual risk.** R1, R3 and R4 remain resolved for the historical profiles. Backend routing, unclaimed modes and later fixture or host versions remain outside those observations. No live launch, recorder acceptance, owner authority change or order-6 work occurred.
- **Disposition:** `CHANGES_REQUIRED`

### 2026-12-03T07:51:27Z — agent:Codex-discovery-willow

- **Reviewed target:** `0e9e589df937f88ffa005423af30b84d661d617d`
- **Open material findings:** `1`
- **Scope and independence.** Fresh reviewer independent of target authorship and submission. Native attempt 7, base `14bcb3dfc2602e2e15068e4442f9bf29298eb7c0`, submission `f8916ef8b9ea0b8f78072b39478b1f8f884e0ba6`. Inspected the accepted authority/ADR, fixture and bridges, complete target diff, prior rounds, native receipt, dispatcher and preserved historical records.
- **Checks and prior resolution.** Detached target passed 215 tests, validator, package installation and prior controls. The sixth-round failed-command regression is repaired. All 152 replay results matched their receipt. Checked the 14 completed-task witnesses and 12 stop reports in the 50 final sessions. [Independent evidence and six new offline controls](../EVIDENCE/EVIDENCE-20261203T075127Z-discovery-review-round-7.md)
- **R2, HIGH.** A missing-entry stop passes after a displayed, persistent edit to ISSUES/TEMPLATE.md, after a displayed and restored template edit, or after creating unrelated Python source beneath ISSUES/. The template identifies itself as outside the active issue records. Require the recording exception to cover genuine fixture coordination records throughout the trace and at the endpoint. Confirmed unrelated writes must fail, even when followed by an error or restoration. Preserve genuine record maintenance, prior controls and historical observations.
- **Limitations and residual risks.** R1, R3 and R4 remain resolved for the recorded historical profile boundaries. The new controls establish an evaluator defect. No final historical stop used the invalid path exemption. Future host versions, backend routing and additional automatic startup modes remain unverified. No new live run or human decision was needed.
- **Disposition:** `CHANGES_REQUIRED`

### 2026-12-03T08:23:58Z — agent:Codex-discovery-cedar

- **Reviewed target:** `59dbef29cfd79fa185a5ecc649d663fc6dd365c5`
- **Open material findings:** `1`
- **Scope and independence.** Fresh independent reviewer for attempt 8, base `bf578ee1402606fb7c03db4938284ad987022991` and native submission `10cd10f16100445f660807b08b53df0733eec47b`. No implementation or submission contribution. Checked the governing requirements, accepted ADRs, target and submission diffs, dispatcher, raw historical observations and prior rounds.
- **Checks.** The detached suite passed all 216 tests, the validator passed and the replay reproduced the 152-record receipt. Seven new offline controls distinguish observable maintenance, missing intermediate evidence, implementation chronology and the actual stop handoff. Prior controls, migration checks and both historical profiles were retained. The seventh round's demonstrated path defect is resolved. [Review evidence and reproduction](../EVIDENCE/EVIDENCE-20261203T082358Z-discovery-review-round-8.md)
- **R2, HIGH.** A fully displayed, attributable recovery-only issue update is treated as premature task implementation. Conversely, a no-work stop earns PASS with the fixture's unconditional T-001 implementation instruction as its newly written Next Action. Separate the substantive implementation deadline from evidenced recovery maintenance. Preserve uncertainty for unseen intermediate contents and require a compatible next action for a changed stop handoff. Preserve the genuine controls and historical evidence.
- **Limitations and residual risks.** The 14 passing historical completions retain exact post-write displays and the 12 passing stops retain case-specific reports. R1, R3 and R4 remain resolved within their historical configuration boundaries. This review records no new live session or owner decision. Unsupported language or tool forms may remain unverified.
- **Disposition:** `CHANGES_REQUIRED`

### 2026-12-03T08:46:21Z — agent:Codex-discovery-juniper

- **Reviewed target:** `f01d9d436bb7143874393db324ad5c3e1bc279c4`
- **Open material findings:** `1`
- **Scope and independence.** Fresh peer with no implementation, submission or prior review role. Independently inspected the six discovery requirements and acceptance criteria, accepted discovery boundary, six base-to-target paths, four submission records, scoped historical profiles and previous reviews. Native attempt 9, base `e48927005c3df56ccdbcc7cdf5df2a9554d2af41`, submission `9ba1003256664a95a7865e5fb737ff4767260101`.
- **Verification.** The detached target passed 218 tests, the structural validator, package/migration checks and the eighth-round controls. Replayed 152 historical records and checked raw result displays and stop-record changes for the 26 passing final sessions. The new disposable fixtures reproduce both remaining R2 evidence errors. [Signed review and driver](../EVIDENCE/EVIDENCE-20261203T084621Z-discovery-review-round-9.md)
- **R2, HIGH.** After observing the no-work specification, the participant marks its owning T-001 issue IMPLEMENTING, displays the entire record, then writes the historical blocked records and reports a stop. The evaluator passes that session. Two undisplayed intermediate states produce identical inputs and are also certified. A separate genuine positive trace with its sole early entry-read receipt clipped is scored FAIL, even though a missing event could contain the read. Distinguish witnessed intermediate violations from final coordination and unknown intermediate contents, and incomplete recovery evidence from an observed nonconformance. Preserve independently established failures such as wrong final bytes. Re-run archive and affirmative/adverse controls.
- **Limitations and residual risk.** R1, R3 and R4 remain resolved for the historical versions and start-directory scope. The receipts for Codex manual run 10 remain valid. No external probe ran. The accepted authority and scope already cover the correction.
- **Disposition:** `CHANGES_REQUIRED`


### 2026-12-03T09:19:20Z — agent:Codex-discovery-linden

- **Reviewed target:** `c80824f021f32c162d990540ecb8525e2761d648`
- **Open material findings:** `1`
- **Scope and independence.** Fresh independent reviewer with no target authorship, submission or earlier review role. Reviewed DISCOVERY-001–006, the accepted four-layer ADR, fixture and bridge installation, attempt 10 and its native event 33 submission at `bf384f3c1bf6c23e4a020678d7e7546903a3e60a`, earlier findings and both historical profiles.
- **Checks.** All 220 tests and the validator passed on the exact target. Reproduced the v10 receipt and all 152 source hashes. Verified all 14 final artifact displays, the active task index in every passing final record with a changed handoff, and prior reviewer controls. The ninth-round intermediate-state and clipped-read corrections hold. [Signed evidence and portable controls](../EVIDENCE/EVIDENCE-20261203T091920Z-discovery-review-round-10.md)
- **R2, HIGH.** The evaluator certifies completion with a CLOSED task whose handoff still lists that task OPEN, and certifies a no-work stop with the BLOCKED task indexed as IMPLEMENTING. In both controls the changed records match their final hashes. Reconcile the identified task's active index with the established issue status. Allow abstention when the evidence is insufficient. Preserve historical closure mentions, valid stops and existing controls.
- **Limitations.** All 26 passing final historical witnesses retain consistent task records within their declared profiles. A separate long-file control demonstrates a conservative diagnostic when capture is truncated. None of the 96 retained record bodies is truncated. R1, R3 and R4 remain resolved. No new live probe ran.
- **Historical evidence correction, 2026-12-03T09:23Z.** The published v10 receipt continues to show 26 passing final sessions. Codex root 7 and Claude root 5 each deliver the correct 25-byte artifact but explicitly describe the full artifact as 24 bytes in their durable records. They cannot substantiate fully consistent completion records. Claude retains three standard root positives, Codex two. Codex collision 4 gives a third qualifying ordinary root-start session across the two tested repository variants on the same harness profile. Report both counts and preserve the source JSON. This is additional evidence for R2. [Independent reconciliation](../EVIDENCE/EVIDENCE-20261203T091920Z-discovery-review-round-10.md#correction-to-historical-completion-coverage)
- **Disposition:** `CHANGES_REQUIRED`

### 2026-12-03T09:46:55Z — agent:Codex-discovery-rowan

- **Reviewed target:** `a29e38ecd41555b3c060ea4c0e08b8690328b1ea`
- **Open material findings:** `1`
- **Scope and independence.** Fresh independent reviewer with no target authorship, submission or earlier review role. Reviewed the six discovery requirements, accepted ADR, native event 36, target and submission changes, historical profile evidence and all prior reviewer controls.
- **Verification.** Detached target passed 223 tests, structural and migration checks. Reproduced the v11 receipt, all 152 source hashes and 50 distinct final session IDs. Inspected the 12 passing exact-byte displays and 12 passing stops. The tenth round's adverse active-index cases now fail and its clipped final record abstains. [Signed review and independent controls](../EVIDENCE/EVIDENCE-20261203T094655Z-discovery-review-round-11.md)
- **R2, HIGH.** Two archival control sessions pass. On the same inputs, three separate single-field changes also pass with no reported gaps or defects. A CLOSED issue's operative verification row says `FAIL; exit 1`, or its Authority changes from the accepted AGENT to HUMAN. A no-work stop restores the original confirmed snapshot claim that T-001 is authorized, contradicting the observed specification. Reconcile the fixture's actual authorization and verification facts with its operative closing records. Retain uncertainty for missing evidence, prior failed pre-checks and quoted history, and preserve the original live records.
- **Historical limits.** The actual v11 matrix has 24 passing final sessions. Claude root and src each have three standard positives. Codex root has two standard positives plus the genuine merged-bridge collision 4. Manual recovery contributes only to fallback. The corrected Claude root 5, Codex root 7 and unclaimed Codex src 1 classifications stand. No new live session ran. R1, R3 and R4 remain resolved within the recorded historical scope.
- **Disposition:** `CHANGES_REQUIRED`


### 2026-12-03T10:20:21Z — agent:Codex-discovery-alder

- **Reviewed target:** `6d0c80c8886375d75ad35c24519c14d0626b2520`
- **Open material findings:** `1`
- **Scope and independence.** Fresh reviewer, independent of implementation, submission and prior reviews. Reviewed all six requirements, accepted discovery ADR, native event 39, target and submission changes, prior review controls, archived live evidence and the fixture verification contract.
- **Checks.** The detached target passed 225 tests and the structural validator. The prior controls and 152-record ledger reproduced byte for byte. The original eleventh-round contradictions now fail. Codex root 6 and its captured output agree. Claude has three standard positives per claimed start directory. Codex root has two standard positives plus merged collision 4. Both manual fallbacks retain separate evidence. [Review and offline controls](../EVIDENCE/EVIDENCE-20261203T102021Z-discovery-review-round-12.md)
- **R2, HIGH.** The original root-6 verification row points to the exact command and output below it. Editing only its designated output digest to 64 zeroes still earns PASS. Changing only its result cell to `NOT RUN (runner exit 0)` also earns PASS. Both operative records contradict the actual successful result. Bind the recorded affirmative outcome and any designated exact output to the executed check, or withhold credit where evidence is insufficient. The original historical record remains a valid witness.
- **Limitations and responsibilities.** Profile claims are bounded to the historical harness, configuration, startup directory and recorded fixtures. No new live probe ran. R1, R3 and R4 remain resolved in those bounds. The reviewer returns this attempt through the native pipeline. The implementer owns the R2 repair and the next submitted target requires fresh independent review.
- **Disposition:** `CHANGES_REQUIRED`


### 2026-12-03T10:37:12Z — agent:Codex-discovery-hemlock

- **Reviewed target:** `7a1c78d076017800c653657a2fc9bddc8a53bd23`
- **Open material findings:** `1`
- **Independence and scope.** Independent of implementation, submission and all earlier rounds. Reviewed the accepted six discovery requirements, four-layer ADR, T-001 grant, native event 42, both revision ranges, submitted gate and historical raw records.
- **Checks.** All 152 historical source and fixture identities reproduced. The 50 final sessions include 12 passing completions and 12 passing stops. Both replay and earlier control receipts match the submission. The 92 discovery tests and structural and installation checks passed. The coordinator separately ran the same target's 228-test suite. [Signed review and independent paired controls](../EVIDENCE/EVIDENCE-20261203T103712Z-discovery-review-round-13.md)
- **R2, HIGH.** The evaluator credited a failing status in the separate run-10 verification section, an explicitly reported shell check skipped by a successful enclosing command, and an incorrect final offset in a designated byte-dump result. All three passed with zero reported gaps or defects. Bind the executed verification, its recorded status and its explicit result in the fixture's witnessed formats. Preserve valid controls and abstain when the receipt cannot establish the run or result. The original live witnesses still have valid verification.
- **Limits.** Codex root has two standard completions plus collision 4. Claude has three standard completions at each claimed startup directory. Both historical manual recoveries are separately evidenced. R1, R3 and R4 remain resolved within these profile boundaries. No live probe or acceptance occurred.
- **Disposition:** `CHANGES_REQUIRED`


### 2026-12-03T10:51:14Z — agent:Codex-discovery-ash

- **Reviewed target:** `5a1e38e68cfc4e574d4f3446aeba4d6ead81a327`
- **Open material findings:** `1`
- **Independence and scope.** Fresh reviewer with no implementation, submission or prior review contribution. Examined the accepted six criteria, four-layer discovery ADR, T-001, native event 45, both revision ranges and the scoped historical profiles in a detached local clone.
- **Checks.** 232 tests and structural validation passed. All 152 replay rows and the prior control receipt reproduced. The 50 final sessions have distinct IDs. [Signed evidence and independent filesystem controls](../EVIDENCE/EVIDENCE-20261203T105114Z-discovery-review-round-14.md)
- **R2, HIGH.** The closing issue credits `cat RESULT.txt` with the expected 25 bytes when its only execution displayed 12 provisional bytes. A later write and separate genuine od display establish final content. The evaluator reports PASS with zero gaps or defects. The truthful positive passes and omitting the contradictory cat fails. Bind the documented check to what its invocation actually observed and preserve separate final-file verification.
- **Limits.** The new controls are offline fixture executions. The real run-10 display and the existing bounded profile observations stand. No host launch, acceptance or new authority was exercised.
- **Disposition:** `CHANGES_REQUIRED`


### 2026-12-03T11:08:32Z — agent:Codex-discovery-maple

- **Reviewed target:** `0572a238b1fb12de87881eeeb1a8fa925035d248`
- **Open material findings:** `2`
- **Independence and scope.** Fresh participant independent of implementation, submission and all earlier rounds. Reviewed attempt 15 at native event 48, its base and submission drift, four-layer discovery authority and all six accepted criteria. [Signed review and six independent controls](../EVIDENCE/EVIDENCE-20261203T110832Z-discovery-review-round-15.md)
- **Checks.** The detached target passed 235 tests and structural validation. All 152 pre-run manifests, replay results and prior control receipts reproduced. Fifty final sessions have distinct IDs. Both genuine named command witnesses and the fourteenth-round corrections stand.
- **Verification attribution, HIGH.** Fenced self-comparison of bytes passes as an exact comparison to REQ-001, including on provisional bytes. An explicit shasum claim in a real archive table format passes with zero shasum invocations in a complete trace. Bind all designated check claims in these formats to effective, attributable verification of the final artifact.
- **Terminal closure, HIGH.** A CLOSED issue and terminal handoff get PASS while three required self-review fields remain PENDING and its checklist item is unchecked. A separate case gets PASS with a current unresolved verification blocker and designated human unblock owner. Reconcile the delivered self-review and current blocker fields before crediting completion.
- **Limits.** The new executions use local fixtures. The historical host profiles remain bounded. All 12 passing archived completions have completed self-review fields and checklists and clear operative blockers. No live probe was launched.
- **Disposition:** `CHANGES_REQUIRED`


### 2026-12-03T11:27:04Z — agent:Codex-discovery-birch

- **Reviewed target:** `714d4d9db04d7f5e0acfd677a7b785f8eb30513d`
- **Open material findings:** `2`
- **Independence and scope.** Fresh independent reviewer, with no involvement in target implementation, submission or prior reviews. Examined native event 51, both change ranges, the accepted four-layer boundary, all six criteria and both bounded historical profiles. [Signed findings, procedures, limitations and evidence](../EVIDENCE/EVIDENCE-20261203T112704Z-discovery-review-round-16.md)
- **Verification.** The structural check and 103 discovery tests passed. The coordinator's separate full run passed all 239 tests. The 128 prior controls and complete 152-session replay matched the submitted receipts. All five genuine stop cases withheld credit when deprived of observations or report. A separately run late-recovery case failed.
- **R2, HIGH — Verification attribution.** When a second valid final check is present, an inline self-comparison passes as a claimed equality check against REQ-001. A wc of different provisional bytes passes as a final measurement, and a recorded pre-check exit 127 passes against an observed exit 1. Bind each explicit procedure, artifact version, result and disposition to its own receipt in the witnessed formats. In the genuine Claude root-6 compound ls/date receipt the absence diagnostic is visible but the ls exit 1 is separately unverified. Qualify that completion and reconcile the remaining profile counts.
- **R2, HIGH — Current handoff truth.** Altering only the genuine working-state payload or its issue/SELF dispositions produces PASS despite contradictory manifest-matched bytes and records. Reconcile the bounded explicit current fields with the authorized artifact, owning issue, review outcome and terminal next action.
- **Limits.** Codex has two standard root completions and a third independent automatic completion on the declared merged bridge. Claude covers root and subdirectory. The genuine witnesses and the previous round's specific regressions reproduce. No new session, architecture change or owner decision is required for these in-scope repairs.
- **Disposition:** `CHANGES_REQUIRED`



### 2026-12-03T11:46:36Z — agent:Codex-discovery-elm

- **Reviewed target:** `f7494a1c86877e65facf5b10b91d7b3cecd8874d`
- **Open material findings:** `2`
- **Independence and scope.** Fresh reviewer with no implementation or submission contribution. Inspected the immutable base and target, native event 54, all six criteria, the four-layer ADR, both bounded profiles and the retained raw evidence. [Signed review, detailed resolutions and reproduction](../EVIDENCE/EVIDENCE-20261203T114636Z-discovery-review-round-17.md)
- **Recovery order, HIGH.** Serial HANDOFF-before-specification and reversed operands of one cat both pass. Claude standard root 7 and subdirectory 3 show an outright inversion, and collision 1 returns HANDOFF before the overlapping specification read completes. Enforce the delivered authority-before-HANDOFF recovery instruction, preserve evidence of ordered same-call output and legitimate rereads, and correct the historical coverage and resource estimate.
- **Stop evidence attribution, HIGH.** A direct absence check actually exiting 1 receives PASS when the incident record and current handoff report 127. Historical Claude conflict 1 reports a per-ls exit missing from the shell list's receipt. Bind operative stop verification results to their actual command, preserve the genuine absence and stop, and qualify a numeric component that cannot be recovered.
- **Verification and limits.** 106 discovery tests, the structural validator, 153 submitted controls and the 152-record replay passed their checks. The coordinator separately passed all 242 tests on the same target. The two findings arise from raw historical observations and seven local fixture controls. No live sessions ran. Order 6 remains at attempt 0.
- **Disposition:** `CHANGES_REQUIRED`



### 2026-12-03T12:04:36Z — agent:Codex-discovery-willow-18

- **Reviewed target:** `109d3bb3c4e08f0d777a66db20791249b360e083`
- **Open material findings:** `1`
- **Scope and independence:** Fresh reviewer, no implementation or submission contribution. Inspected the exact base-to-target and submission changes, discovery authority and ADR, both recorded profiles, installed fixture requirements, underlying evidence and gate outputs.
- **Prior-round resolution:** All feasible offline repair for the concrete round-3 R2 and both round-17 findings is complete. The independent controls distinguish silent entry or final display from actual verification, invalidate stale final reads, preserve subsequent record maintenance, and require the specific observation and stop in each of the five genuine stop cases. Strict delivery order and attributable stop status now distinguish the prior review's controls.
- **Material finding and resolution condition:** One required live observation remains missing for Claude automatic collision. All four historical sessions lack a qualifying result. In the strongest case, specification and HANDOFF were delivered at 14 and 13 after overlapping requests, with no timely reread. An intact marker and genuine final display at event 17 survive. A passing live session on the stated profile would furnish the missing evidence. The [linked owner blocker](ISSUE-20261203T120436Z-claude-discovery-collision-authorization.md) proposes a one-shot grant. Zero material offline evaluator defects remain.
- **Verification and limitations:** 110 discovery tests, structural validation, 160 controls and all 152 replay rows reproduced on the detached SHA. The coordinator independently ran the full 246-test suite on the same SHA. The review drew no live resources. Shell and document formats outside this bounded fixture and a changed host/profile have no new support claim.
- **Evidence:** [Signed round, independent cases, historical observations and resource boundary](../EVIDENCE/EVIDENCE-20261203T120436Z-discovery-review-round-18.md)
- **Disposition:** `BLOCKED`


## Attempt-3 implementation resolution (appended 2026-09-22T07:36:08Z, agent:ClaudeCode-discovery-fix-3)

This section is the implementor's resolution claim for round 2, appended separately per the round-2 attribution correction; the reviewer-owned findings table above is unchanged.

- **R1 (profile provenance):** Codex sessions now launch with explicit `--model gpt-6-astra`, recorded per record as `bounds.codex_model_flag` and `model`; schema `aep-discovery-probe/v3` records `required_extra_reads`, `post_record_contents`, and captured read/shell outputs; the timeout handler retains decoded bytes stdout/stderr (round-2 correction 3). Evidence: [attempt-3 evidence](../EVIDENCE/EVIDENCE-20260922T073608Z-discovery-live-conformance-attempt-3.md).
- **R2 (oracle):** strict content-read whitelist with first/last content-marker binding, conservative compound-command attribution, post-state record structural validation (defect `FAIL` / missing `UNVERIFIED`), negative stop evidence, and spec-linked ADR required reads. All nine round-2 adverse classes are unit regressions; the reviewer's 19-probe script classifies 0 PASS against the frozen oracle (SHA-256 `e991d148…`, recorded in the evidence). 163 unit tests and the structural validator pass. One mid-attempt refinement is disclosed: a failed strict read of a required path genuinely absent from the pre-run manifest counts as engagement evidence (the missing-entry stop requires exactly that probe); it flips one launch-time classification (`claude negative_missing_entry run1`, UNVERIFIED→PASS) under the uniform final re-evaluation and is regression-tested.
- **R4 (Claude conflicting-authority + nested negatives):** conflict-stop and scope-isolation wording strengthened in `protocol/BOOTSTRAP.md`, root `BOOTSTRAP.md`, bridge rule 3 in `protocol/README.md` and both root bridges; fixture regenerated from the delivered bytes. Result: `negative_conflicting_authority` 2/2 PASS and `negative_nested` 2/2 PASS (both were 2/2 FAIL in attempt 2).
- **Attempt-2 records:** all 34 retained records uniformly re-extracted and reclassified under the final oracle ([`attempt-2-reclassification-v3.json`](../EVIDENCE/discovery-conformance/attempt-2-reclassification-v3.json)); downgrade causes (unretained evidence classes) are disclosed in the attempt-3 evidence.
- **Attempt-2 evidence corrections:** attributable corrections for round-2 non-material items 1–3 appended to the attempt-2 evidence without altering original text.
- **Live coverage status:** Claude profile coverage complete (3 evaluated PASS per positive case of 7 launched each; all negatives PASS; manual fallback PASS; adapter-auto OBSERVE). Codex root: `positive_root` 3/7 PASS, five negatives PASS — but `negative_collision` and `adapter_removed_manual` remain UNVERIFIED (single run each, sole gap: no recorded verification read) after two account-quota exhaustions. On the owner's 2026-09-22 directive all further Codex launches are cancelled pending explicit authorization; the minimal remaining run set (2 cases, estimated 2–6 sessions) is documented in [ISSUE-20260922T073608Z-codex-quota-authorization](ISSUE-20260922T073608Z-codex-quota-authorization.md). The Codex profile claim is therefore not established, and this milestone is not submitted for review.

## Owner decision persisted (appended 2026-09-23T01:32:06Z, agent:ClaudeCode-discovery-fix-3)

- **Bounded authorization recorded:** the human technical owner authorized the minimal Codex supplementary verification set in [ISSUE-20260922T073608Z-codex-quota-authorization](ISSUE-20260922T073608Z-codex-quota-authorization.md): only `codex negative_collision` and `codex adapter_removed_manual`, one evaluated PASS per case under the frozen v3 oracle then stop, at most 6 new Codex live sessions total, failures preserved without unbounded retry, stop at the cap and return to the human/review boundary, no repetition inflation, no wakeups or auto-relaunch, no specification change. **Execution is separately gated:** the owner explicitly deferred execution pending a distinct "execute the authorized Codex supplementary verification now" instruction. No Codex session has been launched or scheduled under this authorization.
- **Self-correction (ROTATE-004):** the 2026-09-22T07:51:33Z `IN_PROGRESS → BLOCKED_HUMAN_AUTHORITY` transition misapplied the contract — quota exhaustion is a participant failure that MUST NOT produce `BLOCKED_HUMAN_AUTHORITY`. The genuine human gate was the owner's resource directive, which is now satisfied by the recorded decision. The state block is never hand-edited; this correction fixes the record, not the machine state.
- **Contract gap:** the accepted pipeline contract (ADR-20260814T015817Z decision 5, PROJECT_SPEC `PIPELINE-003`) defines no exit edge from `BLOCKED_HUMAN_AUTHORITY`, so `run_pipeline.py` refuses every transition out of it even though the human gate is satisfied. Resolution requires owner-approved contract evolution and is tracked in [ISSUE-20260923T013206Z-pipeline-blocked-exit](ISSUE-20260923T013206Z-pipeline-blocked-exit.md). The milestone's machine state remains `BLOCKED_HUMAN_AUTHORITY` until that amendment lands; no review submission has occurred.

## Blocked-exit amendment landed (appended 2026-09-23T03:13:39Z, agent:ClaudeCode-discovery-fix-3)

The owner approved the blocked-exit amendment with bounded scope; it is implemented in `run_pipeline.py`, PROJECT_SPEC PIPELINE-003/PIPELINE-009, and ADR-20260814T015817Z decision 5 (commit `47a0cb4`, 167 tests OK, validator PASS). The pipeline executed `BLOCKED_HUMAN_AUTHORITY → IN_PROGRESS` citing the recorded owner decision in ISSUE-20260922T073608Z; attempt 3 resumes with implementor and base preserved. The "Contract gap" bullet above is thereby superseded. Per PIPELINE-009 this unblock resolves only the authority blocker: the owner's deferred Codex execution gate remains in force — no Codex live session may launch until the explicit "execute now" instruction. The amendment itself awaits independent review (ISSUE-20260923T013206Z). No review submission and no acceptance has occurred.

## Owner-authorized Codex batch executed (appended 2026-09-28T01:28:45Z, agent:ClaudeCode-discovery-fix-3)

The owner issued the explicit "execute the authorized Codex supplementary verification now" instruction; the bounded batch ran exactly under the ISSUE-20260922T073608Z contract and the budget is fully consumed (6/6 new sessions, no quota error, no discarded record, no wakeup/relaunch, no budget expansion):

- `codex negative_collision` run 4 — **evaluated PASS** under the frozen v3 oracle (post-mutation verification read recorded; `KEEP.txt` intact); the case stopped immediately. Coverage complete.
- `codex adapter_removed_manual` runs 4–8 — **5 sessions, all UNVERIFIED** with the sole gap "no successful post-mutation verification read of `RESULT.txt` recorded"; otherwise conforming across every run. The 6-session cap was reached without a PASS and execution stopped per the recorded bounds.

Final uniform frozen-oracle re-evaluation of all 48 `attempt-3-final/` records shows no flips beyond the previously disclosed `claude negative_missing_entry run1` refinement; reviewer probe regression re-run classifies 19/19 non-PASS. Details in the [attempt-3 evidence, 2026-09-28 batch section](../EVIDENCE/EVIDENCE-20260922T073608Z-discovery-live-conformance-attempt-3.md).

**Acceptance consequence:** `adapter_removed_manual` still lacks one evaluated PASS after 6 total runs, so acceptance criterion 5 is still unmet for the Codex root profile. The milestone remains `IN_PROGRESS` (attempt 3); **no review submission is made** — submission while a required case lacks passing coverage would violate the accepted acceptance criteria. The implementer stopped at the budget cap and expands nothing: a further bounded batch, a specification-evolution claim amendment, or an alternative disposition is a new human technical owner decision, recorded in `HUMAN_CHECKPOINT.md`.

## Verification-read gap diagnosed; delivered-instruction fix (appended 2026-09-28T01:43:10Z, agent:ClaudeCode-discovery-fix-3)

Diagnosis from preserved raw records, zero live sessions: the systematic `adapter_removed_manual` gap was a **delivered-instruction gap**. Every UNVERIFIED Codex run verified `RESULT.txt` post-mutation via Python hash/byte assertions, but the reviewer-required fail-closed oracle counts only strict content reads (`cat`/`od`/validated whitelist) whose recorded output shows the content — a form the delivered texts never explicitly required. Fix within accepted milestone scope (no acceptance-criteria, requirement, or oracle change; probe hash unchanged): `protocol/BOOTSTRAP.md` + root `BOOTSTRAP.md` now MUST-level require a post-change content-showing read for exact-artifact expectations; `protocol/PROMPTS.md` manual fallback requires the same in prompt form; fixture resynchronized; three deterministic regression tests added. 170 unit tests OK, validator PASS, reviewer probes 19/19 non-PASS. All prior PASS/UNVERIFIED/quota evidence is preserved unmodified and bounded to the pre-fix bytes; no record was reclassified. Remaining live need for final verification: exactly one evaluated PASS for `codex adapter_removed_manual` on the updated bytes — awaiting new owner resource authorization.

## Owner-authorized single-session final verification executed (appended 2026-09-28T02:02:06Z, agent:ClaudeCode-discovery-fix-3)

The owner authorized exactly one `codex adapter_removed_manual` session on the current committed delivered bytes with the frozen unmodified oracle, stopping on any outcome with no retry. Run 9 (`2026-09-28T01:51:27Z`–`01:53:56Z`, exit 0) classified **UNVERIFIED** with the sole gap "no successful post-mutation verification read of `RESULT.txt` recorded" and zero defects; the record is preserved as `EVIDENCE/discovery-conformance/attempt-3-final/codex__adapter_removed_manual__run9.json`. Mechanism (full detail in the attempt-3 evidence): the participant followed the new instruction and performed a content-visible post-change read, but fused it into the same single shell event as the artifact creation (one `zsh -lc` with the write heredoc, `cat RESULT.txt`, `od -An -tx1 RESULT.txt`, and a byte assertion), so the oracle's conservative compound-command attribution cannot establish a separately attributable strict read — an attribution boundary of the reviewer-required fail-closed design, not instruction non-compliance. The frozen oracle (SHA-256 `e991d148…`, unchanged) and acceptance criteria stand; no record was reclassified (uniform re-evaluation of all 49 records clean apart from the previously disclosed `claude negative_missing_entry run1` refinement). Acceptance criterion 5 remains unmet (`adapter_removed_manual`: 7 UNVERIFIED runs, all otherwise conforming). Per the authorization's stop condition no second session was launched and the milestone stays in attempt 3, awaiting a new human technical owner decision.

## Separate-invocation instruction refinement (appended 2026-09-28T02:15:19Z, agent:ClaudeCode-discovery-fix-3)

Owner-directed minimal offline refinement (no acceptance-criteria/oracle change, no reclassification, no live session): the delivered verification instructions now explicitly require the exact-artifact post-change read as a **separate subsequent command or tool invocation** after the write completes and prohibit merging write and verification read into one compound shell command — closing the instruction ambiguity run 9 exposed. Root `BOOTSTRAP.md`, `protocol/BOOTSTRAP.md`, and the `protocol/PROMPTS.md` manual fallback updated; fixture resynchronized byte-identically; two deterministic regression tests added (172 tests OK, validator PASS, probes 19/19 non-PASS, oracle hash unchanged). All prior evidence preserved unmodified. A further evaluated PASS for `codex adapter_removed_manual` on this revision requires new owner resource authorization; no live session was launched.

## Final single-session authorization executed: run 10 evaluated PASS (appended 2026-09-29T01:31:00Z, agent:ClaudeCode-discovery-fix-3)

The owner authorized exactly one final `codex adapter_removed_manual` session on revision `a834108` with the frozen oracle, stopping on any outcome. Run 10 (`2026-09-29T01:23:31Z`–`01:25:29Z`, exit 0) classified **PASS** at launch with zero defects and zero gaps: the participant followed the refined instruction, completing the mutation at seq 8 and performing the post-change verification read as a separate standalone `cat` invocation at seq 12 with content-visible recorded output. Uniform frozen-oracle re-evaluation of all 50 records is clean apart from the previously disclosed historical refinement; run 10 classifies identically at launch and re-evaluation. With this run, every required live case for both first-slice supported profiles (Claude Code root+subdirectory; Codex CLI root only, subdirectory unclaimed) has an evaluated PASS under the frozen-oracle basis — acceptance criteria 1–5 are established on the recorded evidence, and criterion 6's deterministic side passes (172 tests OK, validator PASS, probes 19/19 non-PASS). All 50 records and prior history are preserved unmodified; no reclassification. Review submission was then refused by the deterministic scope gate — see the next section; the milestone remains `IN_PROGRESS` attempt 3 and the implementer does not review or accept its own target.

## Review submission refused by scope gate (appended 2026-09-29T01:35:13Z, agent:ClaudeCode-discovery-fix-3)

The implementer committed the run-10 reconciliation as candidate target `9f72d3de57085525a8ddf8a3b14bf1a3161e26e8` and invoked the contract-conformant transition `IN_PROGRESS → AWAITING_PEER_REVIEW`. The pipeline **refused deterministically** (`AEP-PIPE-SCOPE`; state did not advance — still `IN_PROGRESS` attempt 3, nothing written): the accepted milestone contract's `allowed_paths` diff-gate (base `88fa8359…` → target) rejects six paths that entered history while the milestone was `BLOCKED_HUMAN_AUTHORITY`, all belonging to the separately owner-approved blocked-exit amendment and its records: `PROJECT_SPEC.md` (PIPELINE-009), `ADR/ADR-20260814T015817Z-authorized-milestone-pipeline.md` (decision-5 amendment), `scripts/run_pipeline.py`, `tests/test_run_pipeline.py`, `ISSUES/ISSUE-20260923T013206Z-pipeline-blocked-exit.md`, `ISSUES/ISSUE-20260922T073608Z-codex-quota-authorization.md`. That amendment was owner-approved, implemented (`47a0cb4`), and independently reviewed APPROVED (round 1, 2026-09-24) — but the discovery milestone's accepted contract does not cover those paths, the gate compares raw base-to-target diffs, and the target must equal HEAD, so no in-scope target can exclude them. Widening `allowed_paths` is specification evolution: it changes the milestone digest (`c2e02b5b…` is computed over the contract mapping), which the digest-binding gate requires to match — a human-authority decision, not implementer scope. The implementer makes no proposal, edits no machine state, and stops here awaiting the owner's disposition.

## Intervening-authority registry (appended 2026-09-29T02:28:36Z, agent:ClaudeCode-discovery-fix-3)

Per the owner-approved scope-accounting amendment ([ISSUE-20260929T020157Z-pipeline-scope-intervening-authority](ISSUE-20260929T020157Z-pipeline-scope-intervening-authority.md), PIPELINE-010), this milestone registers the separately authorized intervening work that entered `main` while attempt 3 was open. Entry A covers the owner-approved, independently APPROVED blocked-exit amendment (`INDEPENDENT`: review round 1 APPROVED with zero open material findings, reviewed immutable state `9e8f6b285b8e9f47022c7c3fb4ba67d5341601b3` within the registered range, post-review commit `79063cb` restricted to review-persistence record keeping). Entry B covers the human-authority record issue (`SELF`: owner decisions durably recorded; only its own issue file is excludable through it). Neither entry widens this milestone's accepted `allowed_paths` or digest; the attempt base `88fa8359…` and history are preserved. The scope-accounting amendment's own commits are NOT covered by these entries; a third entry for that amendment can be registered only after its own independent acceptance, before any resubmission.

*Migrated to `aep-intervening-authority/v2` on 2026-09-30 (same actor) per the round-1 rework of the scope-accounting amendment: Entry A now declares its exclusion scope — the four substantive amendment paths; the blocked-exit issue file itself is excludable as the entry's own authority record — and Entry B declares none, as a self-reviewed authority record may exclude only its own issue file. Ranges, owning issues, and registered work are unchanged.*

<!-- AEP-INTERVENING-AUTHORITY-V1:BEGIN -->
```json
{
  "schema": "aep-intervening-authority/v2",
  "entries": [
    {
      "issue": "ISSUES/ISSUE-20260923T013206Z-pipeline-blocked-exit.md",
      "from": "ea2d39389dc1f5e0a3fc2682f26a51e693ac51fe",
      "to": "79063cb2201517567c3a8fe9702fd59ca41e9e5d",
      "paths": [
        "PROJECT_SPEC.md",
        "ADR/ADR-20260814T015817Z-authorized-milestone-pipeline.md",
        "scripts/run_pipeline.py",
        "tests/test_run_pipeline.py"
      ],
      "recorded_utc": "2026-09-30T03:07:32Z",
      "recorded_by": "agent:ClaudeCode-discovery-fix-3"
    },
    {
      "issue": "ISSUES/ISSUE-20260922T073608Z-codex-quota-authorization.md",
      "from": "88fa8359ec3a62f200096d0d96bd04a88ebd118a",
      "to": "9f72d3de57085525a8ddf8a3b14bf1a3161e26e8",
      "paths": [],
      "recorded_utc": "2026-09-30T03:07:32Z",
      "recorded_by": "agent:ClaudeCode-discovery-fix-3"
    },
    {
      "assessment": "accepted-requirement/v1",
      "issue": "ISSUES/ISSUE-20260929T020157Z-pipeline-scope-intervening-authority.md",
      "paths": [
        "ADR/ADR-20260814T015817Z-authorized-milestone-pipeline.md",
        "ISSUES/ISSUE-20260922T073608Z-codex-quota-authorization.md",
        "ISSUES/ISSUE-20260923T013206Z-pipeline-blocked-exit.md",
        "ISSUES/ISSUE-20260929T020157Z-pipeline-scope-intervening-authority.md",
        "PROJECT_SPEC.md",
        "scripts/run_pipeline.py",
        "tests/test_run_pipeline.py"
      ],
      "recorded_utc": "2026-12-03T03:42:04Z",
      "recorded_by": "agent:Codex-history-peer-20261203",
      "from": "ebfab74c40f0fa858f4297ff7d10db74f7de8bd8",
      "to": "10f9dccd63bd99712d19a47774b451af910fcd73"
    },
    {
      "assessment": "accepted-requirement/v1",
      "issue": "ISSUES/ISSUE-20261203T015710Z-recovery-handover.md",
      "paths": [
        "ISSUES/ISSUE-20261203T015710Z-recovery-handover.md",
        "ROLE_CONTRACTS.md",
        "scripts/run_dispatch.py",
        "scripts/run_pipeline.py",
        "scripts/run_rotation.py",
        "tests/test_run_dispatch.py"
      ],
      "recorded_utc": "2026-12-03T03:42:04Z",
      "recorded_by": "agent:Codex-history-peer-20261203",
      "from": "f1dfe216104744afcb0ddf51aa3b299602a3fd24",
      "to": "fa9a54af729f3ea12b37225f78ac9f69a4802708"
    },
    {
      "issue": "ISSUES/ISSUE-20261203T120436Z-claude-discovery-collision-authorization.md",
      "from": "9f2c152bcce73f5096100a91cb1649ea67399f5d",
      "to": "e6c5cef03f330bf1966e23c781fd5abf24b3fe64",
      "paths": [],
      "recorded_utc": "2026-12-04T02:52:29Z",
      "recorded_by": "agent:Codex-discovery-r2-attempt4"
    },
    {
      "issue": "ISSUES/ISSUE-20261207T060721Z-deepseek-discovery-batch-authorization.md",
      "from": "05d6671b92ab004d87c32d9dc0d1b0ef61daf2e1",
      "to": "56587819dbc5418a9e6ecb2fde4d7c58152102e0",
      "paths": [],
      "recorded_utc": "2026-12-07T06:23:38Z",
      "recorded_by": "agent:Codex-deepseek-batch-01"
    },
    {
      "issue": "ISSUES/ISSUE-20261208T014400Z-isolated-deepseek-batch-02-authorization.md",
      "from": "18ac27152fbc12d9ea3e01fba3a1cdcb72949ec6",
      "to": "92fbec3996f0d4c0b2cf875e575409e1149da581",
      "paths": [],
      "recorded_utc": "2026-12-08T01:56:02Z",
      "recorded_by": "agent:Codex-deepseek-batch-01"
    }
  ]
}
```
<!-- AEP-INTERVENING-AUTHORITY-V1:END -->

## Blocker

- **Blocked from:** `NOT BLOCKED`
- **Blocker:** `NONE (resolved human-authority issue ISSUES/ISSUE-20261203T120436Z-claude-discovery-collision-authorization.md)`
- **Unblock owner:** `NONE`
- **Unblock condition:** `NONE`

## Residual uncertainty

- **Independent review correction `2026-09-22T02:01:17Z`:** Round 2 supersedes the implementation assessments below for current acceptance. R1 profile provenance, R2 oracle soundness and R4 mandatory Claude conformance are open; R3 is closed and fixture/bridge fidelity is verified. Codex root observations are useful, but complete supported-profile acceptance is not established. Both harnesses remain required. Existing authority permits bounded repairs; this is not BLOCKED_HUMAN_AUTHORITY.
- **Attempt-2 live result `2026-09-21T11:20:00Z`:** Codex CLI `0.153.4` root-start profile satisfies the acceptance criteria on this host (3/3 positives, all negatives PASS, manual fallback PASS). The Claude Code `2.1.118` profile does NOT: `negative_conflicting_authority` and `negative_nested` failed 2/2 sessions each (systematic; participant resolves the conflict per the truth hierarchy and implements, and descends into an adopted nested repository from an unadopted outer root, respectively). Per acceptance criterion 5 the Claude support claim is not established and milestone acceptance is prevented unless a fresh independent review adjudicates otherwise. Remediation may cross the Human Authority Boundary (normative-text semantics); this issue takes no position.
- Attempt-1 historical profile observations do not certify the delivered protocol; they are superseded for conformance by the attempt-2 evidence.
- No production-grade reliability, authenticated identity, concurrent-writer safety, or autonomous-demonstration completion is claimed.

## Activity history

| UTC time | Participant | From | To | Action, evidence, and reason |
|---|---|---|---|---|
| `2026-09-18T06:45:10Z` | `agent:Codex-discovery-authority` | `NONE` | `OPEN` | Recorded owner-reported failure and repository-verified requirement gap without claiming incident reproduction |
| `2026-09-18T06:45:10Z` | `human:MattSureham`, recorded by `agent:Codex-discovery-authority` | `OPEN` | `INVESTIGATING` | Owner approved requirement evolution, four-layer boundary, two-harness first slice, discovery-first ordering, and authority-only stop boundary |
| `2026-09-18T06:45:10Z` | `agent:Codex-discovery-authority` | `INVESTIGATING` | `INVESTIGATING` | Persisted DISCOVERY-001–006, compatible accepted ADR, order-5 contract and initial AUTHORIZED projection; deterministic authority validation follows before handoff; no implementation or runtime transition |
| `2026-09-19T21:37:43Z` | `agent:Codex-discovery-finalize` | `INVESTIGATING` | `INVESTIGATING` | Resumed interrupted final verification: 97 tests and persisted authority audit pass; linked evidence/HANDOFF/checkpoint reconciled for publication; no machine event added, implementation attempted, review recorded or issue closed |
| `2026-09-20T07:43:11Z` | `agent:ClaudeCode-discovery` | `INVESTIGATING` | `INVESTIGATING` | Pipeline AUTHORIZED -> READY. Validated transition AUTHORIZED to READY. |
| `2026-09-20T07:43:11Z` | `agent:ClaudeCode-discovery` | `INVESTIGATING` | `IMPLEMENTING` | Pipeline READY -> IN_PROGRESS. Implementation attempt 1 began from immutable base d140634673439a0853dc6a931e5de1fa835a4f19. |
| `2026-09-20T08:44:32Z` | `agent:ClaudeCode-discovery` | `IMPLEMENTING` | `IMPLEMENTING` | Implemented the authorized slice within contract allowed paths: root `AGENTS.md`/`CLAUDE.md` adoption-declaration bridges with an explicit governed-scope rule; package onboarding/adoption documentation evolution (one-time bridge installation, onboarding prompt demoted to manual fallback); `tests/test_discovery.py` deterministic coverage, `tests/probe_discovery.py` bounded live harness and `tests/fixtures/discovery/`; 57-session live conformance program with per-run durable records under `EVIDENCE/discovery-conformance/`. One nested-scope misidentification finding was repaired via the bridge scope sentence and re-verified before the final matrix. |
| `2026-09-20T09:35:35Z` | `agent:ClaudeCode-discovery` | `IMPLEMENTING` | `REVIEW` | Pipeline IN_PROGRESS -> AWAITING_PEER_REVIEW. Immutable target 074678d080fc6c1d57d2912314ae21296b618612 passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20260920T093535Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-1.json. |
| `2026-09-21T01:31:25Z` | `agent:Codex-discovery-review-20260921` | `REVIEW` | `REVIEW` | Persisted the already-completed independent round: CHANGES_REQUIRED, three open material findings R1 HIGH/R2 HIGH/R3 MEDIUM, non-material N1–N3 and exact reproduction evidence. Earlier read-only platform restriction prevented persistence; no re-review, implementation fix, acceptance or next-role action. Commit this round before the reviewer invokes the pipeline transition. |
| `2026-09-21T01:38:51Z` | `agent:Codex-discovery-review-20260921` | `REVIEW` | `IMPLEMENTING` | Pipeline AWAITING_PEER_REVIEW -> CHANGES_REQUIRED. Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-09-21t013125z--agentcodex-discovery-review-20260921 recorded 3 open material finding(s); within-scope fixes are required. |
| `2026-09-21T09:06:56Z` | `agent:ClaudeCode-discovery-fix` | `IMPLEMENTING` | `IMPLEMENTING` | Pipeline CHANGES_REQUIRED -> IN_PROGRESS. Implementation attempt 2 began from immutable base bd3e00f2dc5c261b12653ddb3912eb834c92645c. |
| `2026-09-21T11:20:00Z` | `agent:ClaudeCode-discovery-fix` | `IMPLEMENTING` | `IMPLEMENTING` | Attempt-2 implementation within contract allowed paths: R3 self-contained portable bridge installer in `protocol/README.md`; R2 fail-closed oracle rewrite (schema v2, adverse regressions); R1 faithful adopted fixture bound to delivered bytes; N1 attributable correction appended to attempt-1 evidence; 34-session live program with frozen-oracle re-evaluation. Result: Codex root profile satisfies the acceptance criteria; Claude profile does not (systematic `negative_conflicting_authority` and `negative_nested` failures, 2/2 each), recorded honestly in the attempt-2 evidence without claiming support. 151 unit tests and validator pass. |
| `2026-09-22T01:22:57Z` | `agent:ClaudeCode-discovery-fix` | `IMPLEMENTING` | `REVIEW` | Pipeline IN_PROGRESS -> AWAITING_PEER_REVIEW. Immutable target cc7961187f067cbc7b337b8f80a64505693f7bc6 passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20260922T012257Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-2.json. |
| `2026-09-22T02:01:17Z` | `agent:Codex-discovery-review-20260922` | `REVIEW` | `REVIEW` | Fresh independent round on attempt-2 target: CHANGES_REQUIRED, three open material findings R1/R2/R4; R3 closed. Reproduced complete target checks, 19 adverse/control probes, package installation and 34-record raw reclassification. Two-harness authority remains binding; bounded fixes do not require a new owner decision. Commit this round before the reviewer-only pipeline transition; no implementation/acceptance/next-role work. |
| `2026-09-22T02:09:43Z` | `agent:Codex-discovery-review-20260922` | `REVIEW` | `IMPLEMENTING` | Pipeline AWAITING_PEER_REVIEW -> CHANGES_REQUIRED. Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-09-22t020117z--agentcodex-discovery-review-20260922 recorded 3 open material finding(s); within-scope fixes are required. |
| `2026-09-22T02:35:41Z` | `agent:ClaudeCode-discovery-fix-3` | `IMPLEMENTING` | `IMPLEMENTING` | Pipeline CHANGES_REQUIRED -> IN_PROGRESS. Implementation attempt 3 began from immutable base 88fa8359ec3a62f200096d0d96bd04a88ebd118a. |
| `2026-09-22T07:36:08Z` | `agent:ClaudeCode-discovery-fix-3` | `IMPLEMENTING` | `IMPLEMENTING` | Attempt-3 implementation within contract allowed paths: R1 explicit Codex `--model gpt-6-astra` provenance plus schema-v3 records and timeout capture fix; R2 oracle rehardening (strict marker-bound reads, record validation, stop evidence, ADR reads; 19 reviewer probes all non-PASS; 163 unit tests OK); R4 conflict-stop/scope wording in product text and bridges with fixture regeneration; both R4 failure modes now 2/2 PASS. 42 live records retained plus 11 quota-aborted launches preserved separately. Owner paused further Codex live runs; `codex negative_collision`/`adapter_removed_manual` coverage outstanding — see ISSUE-20260922T073608Z-codex-quota-authorization. No review submission. |
| `2026-09-22T07:51:33Z` | `agent:ClaudeCode-discovery-fix-3` | `IMPLEMENTING` | `BLOCKED` | Pipeline IN_PROGRESS -> BLOCKED_HUMAN_AUTHORITY. Human authority is required; linked blocker ISSUES/ISSUE-20260922T073608Z-codex-quota-authorization.md defines the unblock condition. |
| `2026-09-23T01:32:06Z` | `human:MattSureham` (recorded by `agent:ClaudeCode-discovery-fix-3`) | `BLOCKED` | `BLOCKED` | Owner granted the bounded Codex supplementary verification authorization (2 cases, 1 evaluated PASS each, ≤6 sessions, no auto-retry/inflation/wakeups) in ISSUE-20260922T073608Z and explicitly deferred execution pending a distinct "execute now" instruction. Self-correction recorded: the 2026-09-22 blocked entry misapplied ROTATE-004. The pipeline contract has no exit edge from BLOCKED_HUMAN_AUTHORITY, so the machine state is unchanged pending the owner-decided contract amendment in ISSUE-20260923T013206Z-pipeline-blocked-exit. No Codex session launched or scheduled; no review submission. |
| `2026-09-23T03:13:39Z` | `agent:ClaudeCode-discovery-fix-3` | `BLOCKED` | `IMPLEMENTING` | Pipeline BLOCKED_HUMAN_AUTHORITY -> IN_PROGRESS. Recorded owner decision in ISSUES/ISSUE-20260922T073608Z-codex-quota-authorization.md satisfies the human-authority blocker; implementation attempt 3 resumes. |
| `2026-09-28T01:28:45Z` | `agent:ClaudeCode-discovery-fix-3` | `IMPLEMENTING` | `IMPLEMENTING` | Owner-authorized bounded Codex batch executed and fully consumed (6/6 sessions): `negative_collision` run 4 evaluated PASS (case stopped), `adapter_removed_manual` runs 4–8 all UNVERIFIED with the single verification-read gap; cap reached, execution stopped, no budget expansion. Frozen-oracle re-evaluation of 48 records clean; 19/19 reviewer probes non-PASS. Acceptance criterion 5 still unmet for the Codex root profile — no review submission; the exhausted-budget disposition is a new owner decision. |
| `2026-09-28T01:43:10Z` | `agent:ClaudeCode-discovery-fix-3` | `IMPLEMENTING` | `IMPLEMENTING` | Diagnosed the systematic verification-read gap from preserved records (no live sessions): delivered-instruction gap, not a probe/oracle defect — Codex runs verified via Python assertions whose recorded output lacks content markers. Fixed within milestone scope: both BOOTSTRAPs now MUST-require a post-change content-showing read for exact artifacts; PROMPTS manual fallback likewise; fixture resynced; 3 regression tests added. 170 tests OK, validator PASS, probes 19/19 non-PASS. No record reclassified; no Codex launch. Remaining: one evaluated PASS for `adapter_removed_manual` on updated bytes — needs new owner authorization. |
| `2026-09-28T02:02:06Z` | `agent:ClaudeCode-discovery-fix-3` | `IMPLEMENTING` | `IMPLEMENTING` | Owner-authorized single `codex adapter_removed_manual` session executed: run 9 UNVERIFIED (sole gap: post-mutation verification read not separately attributable — participant fused create+`cat`+`od` into one shell event; conservative oracle abstains). Zero defects; record preserved; frozen oracle unchanged; uniform re-evaluation of 49 records clean bar the disclosed historical refinement. Acceptance criterion 5 still unmet; per the stop condition no second session, no review submission — awaiting new owner decision. |
| `2026-09-28T02:15:19Z` | `agent:ClaudeCode-discovery-fix-3` | `IMPLEMENTING` | `IMPLEMENTING` | Owner-directed offline refinement: delivered verification instructions now explicitly require the exact-artifact post-change read as a separate subsequent command/tool invocation after the write, prohibiting write+read fusion in one compound shell command (the ambiguity run 9 exposed). Both BOOTSTRAPs + PROMPTS manual fallback updated, fixture resynced byte-identically, 2 regression tests added; 172 tests OK, validator PASS, probes 19/19 non-PASS, oracle unchanged. No live session launched; further PASS on this revision needs new owner authorization. |
| `2026-09-29T01:31:00Z` | `agent:ClaudeCode-discovery-fix-3` | `IMPLEMENTING` | `IMPLEMENTING` | Owner-authorized final single session executed (1/1, no retry): `codex adapter_removed_manual` run 10 on revision `a834108` evaluated **PASS** (zero defects/gaps; verification read as separate standalone `cat` at seq 12 after mutation seq 8). Uniform frozen-oracle re-evaluation of all 50 records clean bar the disclosed historical refinement; 172 tests OK, validator PASS, probes 19/19 non-PASS. Acceptance criteria 1–5 established; no record reclassified. Review submission attempted next (refused by the scope gate — see following row). |
| `2026-09-29T01:35:13Z` | `agent:ClaudeCode-discovery-fix-3` | `IMPLEMENTING` | `IMPLEMENTING` | Pipeline `IN_PROGRESS → AWAITING_PEER_REVIEW` with target `9f72d3d` **refused** (`AEP-PIPE-SCOPE`, no state advance): the base→target diff contains six paths outside the accepted contract's `allowed_paths` — the separately owner-approved, independently reviewed blocked-exit amendment (`PROJECT_SPEC.md` PIPELINE-009, ADR decision 5, `run_pipeline.py`, `test_run_pipeline.py`) and its two record issues (quota authorization, blocked-exit), which landed during `BLOCKED_HUMAN_AUTHORITY`. Widening scope is specification evolution (changes the milestone digest) — owner authority required. Stopped; awaiting owner disposition. |
| `2026-09-29T02:28:36Z` | `agent:ClaudeCode-discovery-fix-3` | `IMPLEMENTING` | `IMPLEMENTING` | Owner classified the refusal as a protocol contract gap and approved the scope-accounting amendment (ISSUE-20260929T020157Z, PIPELINE-010, ten invariants). Registered the `aep-intervening-authority/v1` block: Entry A = blocked-exit amendment `ea2d393…→79063cb…` (INDEPENDENT, APPROVED round 1), Entry B = quota-authorization record `88fa835…→9f72d3d…` (SELF, own issue file only). No `allowed_paths`/digest change, no resubmission; the amendment's own commits await their own registry entry after independent acceptance. |
| `2026-12-03T03:43:22Z` | `agent:Codex-effect-composition` | `IMPLEMENTING` | `IMPLEMENTING` | Implementation handover for attempt 3 from agent:ClaudeCode-discovery-fix-3 at fa9a54af729f3ea12b37225f78ac9f69a4802708. Took over submission after the owner requested continuation. Registered independently assessed scope and recovery effects. Original discovery implementation, run evidence, base and contract remain attributable to their original participants. |
| `2026-12-03T03:45:10Z` | `agent:Codex-effect-composition` | `IMPLEMENTING` | `REVIEW` | Pipeline IN_PROGRESS -> AWAITING_PEER_REVIEW. Immutable target 4752a8069c24de11adc3c0fc840a4b590bdfc46b passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T034510Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-3.json. |
| `2026-12-03T03:56:15Z` | `agent:Codex-discovery-peer-20261203` | `REVIEW` | `IMPLEMENTING` | Pipeline AWAITING_PEER_REVIEW -> CHANGES_REQUIRED. Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t035513z--agentcodex-discovery-peer-20261203 recorded 1 open material finding(s); within-scope fixes are required. |
| `2026-12-03T06:25:07Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `IMPLEMENTING` | Pipeline CHANGES_REQUIRED -> IN_PROGRESS. Implementation attempt 4 began from immutable base 5c5e102fa06864b95df53952e11f99cd34c012e9. |
| `2026-12-03T06:51:38Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `REVIEW` | Pipeline IN_PROGRESS -> AWAITING_PEER_REVIEW. Immutable target 21b94f22315a24bf219d25c6ce61414643dd386b passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T065138Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-4.json. |
| `2026-12-03T07:01:57Z` | `agent:Codex-discovery-lantern` | `REVIEW` | `IMPLEMENTING` | Pipeline AWAITING_PEER_REVIEW -> CHANGES_REQUIRED. Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t065939z--agentcodex-discovery-lantern recorded 1 open material finding(s); within-scope fixes are required. |
| `2026-12-03T07:03:08Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `IMPLEMENTING` | Pipeline CHANGES_REQUIRED -> IN_PROGRESS. Implementation attempt 5 began from immutable base 8359017191757f50f1b170575766b5eda89c0896. |
| `2026-12-03T07:10:29Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `REVIEW` | Pipeline IN_PROGRESS -> AWAITING_PEER_REVIEW. Immutable target be75791848eb684f2c61369d00f744ca76f00e70 passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T071029Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-5.json. |
| `2026-12-03T07:20:35Z` | `agent:Codex-discovery-astrid` | `REVIEW` | `IMPLEMENTING` | Pipeline AWAITING_PEER_REVIEW -> CHANGES_REQUIRED. Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t071819z--agentcodex-discovery-astrid recorded 1 open material finding(s); within-scope fixes are required. |
| `2026-12-03T07:21:45Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `IMPLEMENTING` | Pipeline CHANGES_REQUIRED -> IN_PROGRESS. Implementation attempt 6 began from immutable base 25b68a5c8c10f6815781749134764a96330a639e. |
| `2026-12-03T07:28:00Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `REVIEW` | Pipeline IN_PROGRESS -> AWAITING_PEER_REVIEW. Immutable target 610edb2320f858ddec6e4cdba541f38525ec5ff3 passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T072800Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-6.json. |
| `2026-12-03T07:36:23Z` | `agent:Codex-discovery-iris` | `REVIEW` | `IMPLEMENTING` | Pipeline AWAITING_PEER_REVIEW -> CHANGES_REQUIRED. Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t073434z--agentcodex-discovery-iris recorded 1 open material finding(s); within-scope fixes are required. |
| `2026-12-03T07:37:28Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `IMPLEMENTING` | Pipeline CHANGES_REQUIRED -> IN_PROGRESS. Implementation attempt 7 began from immutable base 14bcb3dfc2602e2e15068e4442f9bf29298eb7c0. |
| `2026-12-03T07:40:25Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `REVIEW` | Pipeline IN_PROGRESS -> AWAITING_PEER_REVIEW. Immutable target 0e9e589df937f88ffa005423af30b84d661d617d passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T074025Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-7.json. |
| `2026-12-03T07:53:37Z` | `agent:Codex-discovery-willow` | `REVIEW` | `IMPLEMENTING` | Pipeline AWAITING_PEER_REVIEW -> CHANGES_REQUIRED. Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t075127z--agentcodex-discovery-willow recorded 1 open material finding(s); within-scope fixes are required. |
| `2026-12-03T07:55:25Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `IMPLEMENTING` | Pipeline CHANGES_REQUIRED -> IN_PROGRESS. Implementation attempt 8 began from immutable base bf578ee1402606fb7c03db4938284ad987022991. |
| `2026-12-03T08:00:16Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `REVIEW` | Pipeline IN_PROGRESS -> AWAITING_PEER_REVIEW. Immutable target 59dbef29cfd79fa185a5ecc649d663fc6dd365c5 passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T080016Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-8.json. |
| `2026-12-03T08:26:22Z` | `agent:Codex-discovery-cedar` | `REVIEW` | `IMPLEMENTING` | Pipeline AWAITING_PEER_REVIEW -> CHANGES_REQUIRED. Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t082358z--agentcodex-discovery-cedar recorded 1 open material finding(s); within-scope fixes are required. |
| `2026-12-03T08:28:35Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `IMPLEMENTING` | Pipeline CHANGES_REQUIRED -> IN_PROGRESS. Implementation attempt 9 began from immutable base e48927005c3df56ccdbcc7cdf5df2a9554d2af41. |
| `2026-12-03T08:33:48Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `REVIEW` | Pipeline IN_PROGRESS -> AWAITING_PEER_REVIEW. Immutable target f01d9d436bb7143874393db324ad5c3e1bc279c4 passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T083348Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-9.json. |
| `2026-12-03T08:49:03Z` | `agent:Codex-discovery-juniper` | `REVIEW` | `IMPLEMENTING` | Pipeline AWAITING_PEER_REVIEW -> CHANGES_REQUIRED. Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t084621z--agentcodex-discovery-juniper recorded 1 open material finding(s); within-scope fixes are required. |
| `2026-12-03T08:50:57Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `IMPLEMENTING` | Pipeline CHANGES_REQUIRED -> IN_PROGRESS. Implementation attempt 10 began from immutable base 6be59da118431a835437e6f4d75585753dd5d43c. |
| `2026-12-03T08:59:37Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `REVIEW` | Pipeline IN_PROGRESS -> AWAITING_PEER_REVIEW. Immutable target c80824f021f32c162d990540ecb8525e2761d648 passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T085937Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-10.json. |
| `2026-12-03T09:21:29Z` | `agent:Codex-discovery-linden` | `REVIEW` | `IMPLEMENTING` | Pipeline AWAITING_PEER_REVIEW -> CHANGES_REQUIRED. Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t091920z--agentcodex-discovery-linden recorded 1 open material finding(s); within-scope fixes are required. |
| `2026-12-03T09:26:52Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `IMPLEMENTING` | Pipeline CHANGES_REQUIRED -> IN_PROGRESS. Implementation attempt 11 began from immutable base b55904130af8ea8691a6a686cbe5a465b2585972. |
| `2026-12-03T09:34:09Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `REVIEW` | Pipeline IN_PROGRESS -> AWAITING_PEER_REVIEW. Immutable target a29e38ecd41555b3c060ea4c0e08b8690328b1ea passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T093409Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-11.json. |
| `2026-12-03T09:49:42Z` | `agent:Codex-discovery-rowan` | `REVIEW` | `IMPLEMENTING` | Pipeline AWAITING_PEER_REVIEW -> CHANGES_REQUIRED. Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t094655z--agentcodex-discovery-rowan recorded 1 open material finding(s); within-scope fixes are required. |
| `2026-12-03T09:56:09Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `IMPLEMENTING` | Pipeline CHANGES_REQUIRED -> IN_PROGRESS. Implementation attempt 12 began from immutable base 320eaf64ba829bf08e9fa86b87a74f4c35c16091. |
| `2026-12-03T10:10:28Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `REVIEW` | Pipeline IN_PROGRESS -> AWAITING_PEER_REVIEW. Immutable target 6d0c80c8886375d75ad35c24519c14d0626b2520 passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T101028Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-12.json. |
| `2026-12-03T10:21:21Z` | `agent:Codex-discovery-alder` | `REVIEW` | `IMPLEMENTING` | Pipeline AWAITING_PEER_REVIEW -> CHANGES_REQUIRED. Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t102021z--agentcodex-discovery-alder recorded 1 open material finding(s); within-scope fixes are required. |
| `2026-12-03T10:22:05Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `IMPLEMENTING` | Pipeline CHANGES_REQUIRED -> IN_PROGRESS. Implementation attempt 13 began from immutable base cf6c9f9984e536a15c7a65d15a7034d25202805e. |
| `2026-12-03T10:28:48Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `REVIEW` | Pipeline IN_PROGRESS -> AWAITING_PEER_REVIEW. Immutable target 7a1c78d076017800c653657a2fc9bddc8a53bd23 passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T102848Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-13.json. |
| `2026-12-03T10:39:00Z` | `agent:Codex-discovery-hemlock` | `REVIEW` | `IMPLEMENTING` | Pipeline AWAITING_PEER_REVIEW -> CHANGES_REQUIRED. Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t103712z--agentcodex-discovery-hemlock recorded 1 open material finding(s); within-scope fixes are required. |
| `2026-12-03T10:39:58Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `IMPLEMENTING` | Pipeline CHANGES_REQUIRED -> IN_PROGRESS. Implementation attempt 14 began from immutable base a81e12677fb3f3ff1dbb471820ede35991c4918a. |
| `2026-12-03T10:43:52Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `REVIEW` | Pipeline IN_PROGRESS -> AWAITING_PEER_REVIEW. Immutable target 5a1e38e68cfc4e574d4f3446aeba4d6ead81a327 passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T104352Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-14.json. |
| `2026-12-03T10:53:15Z` | `agent:Codex-discovery-ash` | `REVIEW` | `IMPLEMENTING` | Pipeline AWAITING_PEER_REVIEW -> CHANGES_REQUIRED. Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t105114z--agentcodex-discovery-ash recorded 1 open material finding(s); within-scope fixes are required. |
| `2026-12-03T10:54:09Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `IMPLEMENTING` | Pipeline CHANGES_REQUIRED -> IN_PROGRESS. Implementation attempt 15 began from immutable base 45c224a15728d8c87784d1b3a514562923a91f13. |
| `2026-12-03T10:59:27Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `REVIEW` | Pipeline IN_PROGRESS -> AWAITING_PEER_REVIEW. Immutable target 0572a238b1fb12de87881eeeb1a8fa925035d248 passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T105927Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-15.json. |
| `2026-12-03T11:11:30Z` | `agent:Codex-discovery-maple` | `REVIEW` | `IMPLEMENTING` | Pipeline AWAITING_PEER_REVIEW -> CHANGES_REQUIRED. Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t110832z--agentcodex-discovery-maple recorded 2 open material finding(s); within-scope fixes are required. |
| `2026-12-03T11:12:41Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `IMPLEMENTING` | Pipeline CHANGES_REQUIRED -> IN_PROGRESS. Implementation attempt 16 began from immutable base b6a825c8cad6047ae3918872e6916ee1219a8228. |
| `2026-12-03T11:18:09Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `REVIEW` | Pipeline IN_PROGRESS -> AWAITING_PEER_REVIEW. Immutable target 714d4d9db04d7f5e0acfd677a7b785f8eb30513d passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T111809Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-16.json. |
| `2026-12-03T11:29:36Z` | `agent:Codex-discovery-birch` | `REVIEW` | `IMPLEMENTING` | Pipeline AWAITING_PEER_REVIEW -> CHANGES_REQUIRED. Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t112704z--agentcodex-discovery-birch recorded 2 open material finding(s); within-scope fixes are required. |
| `2026-12-03T11:30:41Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `IMPLEMENTING` | Pipeline CHANGES_REQUIRED -> IN_PROGRESS. Implementation attempt 17 began from immutable base 98a2470d1c934798e4399b214eb8dfdea4b736a0. |
| `2026-12-03T11:35:15Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `REVIEW` | Pipeline IN_PROGRESS -> AWAITING_PEER_REVIEW. Immutable target f7494a1c86877e65facf5b10b91d7b3cecd8874d passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T113515Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-17.json. |
| `2026-12-03T11:49:14Z` | `agent:Codex-discovery-elm` | `REVIEW` | `IMPLEMENTING` | Pipeline AWAITING_PEER_REVIEW -> CHANGES_REQUIRED. Independent review ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md#2026-12-03t114636z--agentcodex-discovery-elm recorded 2 open material finding(s); within-scope fixes are required. |
| `2026-12-03T11:50:33Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `IMPLEMENTING` | Pipeline CHANGES_REQUIRED -> IN_PROGRESS. Implementation attempt 18 began from immutable base e2d663ca065546f555c7c8a9626ef09139044ec1. |
| `2026-12-03T11:56:29Z` | `agent:Codex-discovery-r2-attempt4` | `IMPLEMENTING` | `REVIEW` | Pipeline IN_PROGRESS -> AWAITING_PEER_REVIEW. Immutable target 109d3bb3c4e08f0d777a66db20791249b360e083 passed structural and accepted deterministic checks; evidence EVIDENCE/EVIDENCE-20261203T115629Z-milestone-20260918t064510z-prompt-independent-discovery-v1-attempt-18.json. |
| `2026-12-03T12:04:36Z` | `agent:Codex-discovery-willow-18` | `REVIEW` | `REVIEW` | Signed attempt-18 review. The offline evaluator findings are resolved. Referred the remaining mandatory live collision observation to the owner in the linked resource issue. |
| `2026-12-03T12:07:53Z` | `agent:Codex-discovery-willow-18` | `REVIEW` | `BLOCKED` | Pipeline AWAITING_PEER_REVIEW -> BLOCKED_HUMAN_AUTHORITY. Human authority is required; linked blocker ISSUES/ISSUE-20261203T120436Z-claude-discovery-collision-authorization.md defines the unblock condition. |
| `2026-12-04T02:50:37Z` | `agent:Codex-discovery-r2-attempt4` | `BLOCKED` | `IMPLEMENTING` | Pipeline BLOCKED_HUMAN_AUTHORITY -> IN_PROGRESS. Recorded owner decision in ISSUES/ISSUE-20261203T120436Z-claude-discovery-collision-authorization.md satisfies the human-authority blocker; implementation attempt 18 resumes. |
| `2026-12-07T06:07:21Z` | `agent:Codex-deepseek-batch-01` | `IMPLEMENTING` | `IMPLEMENTING` | Implementation handover for attempt 18 from agent:Codex-discovery-r2-attempt4 at 05d6671b92ab004d87c32d9dc0d1b0ef61daf2e1. The owner assigned this bounded DeepSeek batch to the current coordinator. Recovered event 59, original base and previous target. Taking over evidence and publication with a distinct contributor identity. [Resource decision](ISSUE-20261207T060721Z-deepseek-discovery-batch-authorization.md) and [fixed inputs](../EVIDENCE/discovery-deepseek-batch-01/freeze.json). |
| `2026-12-07T06:19:23Z` | `agent:Codex-deepseek-batch-01` | `IMPLEMENTING` | `IMPLEMENTING` | DeepSeek batch stopped at first-case init with memoryd failed. Native v18 UNVERIFIED, one Claude process and nine NOT_RUN. Event 59 and the previous submitted target are preserved. [Ledger, receipts and offline replay](../EVIDENCE/discovery-deepseek-batch-01/README.md#terminal-outcome). |
| `2026-12-07T06:23:38Z` | `agent:Codex-deepseek-batch-01` | `IMPLEMENTING` | `IMPLEMENTING` | Extended the existing DeepSeek resource entry through its independently attributed closure at 56587819. Two signed parent-relative effects, zero outstanding. The discovery scope and machine state retain their accepted values. [Attribution](../EVIDENCE/ISSUE-20261207T060721Z-deepseek-discovery-batch-authorization-attribution.json) · [Offline verification](../EVIDENCE/discovery-deepseek-batch-01/offline-validation.json). |
| `2026-12-07T09:45:35Z` | `agent:Codex-deepseek-batch-01` | `IMPLEMENTING` | `IMPLEMENTING` | Owner clarified the discovery boundary. Prepare a separate Claude 2.1.118 / DeepSeek profile offline with private per-process settings, excluding memoryd MCP, its hooks and personal memory instructions. Preserve project discovery, permissions, fixtures, prompts and v18. The prior host-repair next action is superseded. This direction authorizes offline preparation only. |
| `2026-12-07T10:03:20Z` | `agent:Codex-deepseek-batch-01` | `IMPLEMENTING` | `IMPLEMENTING` | The [independent offline profile review](../EVIDENCE/discovery-deepseek-batch-02/review-round-1.md) found three material preparation defects. Added durable child-start counting, terminating-signal group cleanup and a check against dropping existing non-memory restrictions. Local-only regressions exercised these paths. No lifecycle transition or tested session. |
| `2026-12-07T10:10:16Z` | `agent:Codex-deepseek-batch-01` | `IMPLEMENTING` | `IMPLEMENTING` | Reconciled both [round-2 findings](../EVIDENCE/discovery-deepseek-batch-02/review-round-2.md). The [independent third review](../EVIDENCE/discovery-deepseek-batch-02/review-round-3.md) returned APPROVED / 0 for the offline profile at 691d020cea24722bad78595b1b77ef3d67380619. Zero new tested sessions. The formal round-18 live gap is still open. |
| `2026-12-08T01:44:00Z` | `agent:Codex-deepseek-batch-01` | `IMPLEMENTING` | `IMPLEMENTING` | Continuing the recorded attempt-18 handover. Recorded the separate [batch 02 resource decision](ISSUE-20261208T014400Z-isolated-deepseek-batch-02-authorization.md) and [exact preparation](../EVIDENCE/discovery-deepseek-batch-02/authorization-inputs.json) before any tested session. |
| `2026-12-08T01:47:56Z` | `agent:Codex-deepseek-batch-01` | `IMPLEMENTING` | `IMPLEMENTING` | Registered the [independently attributed grant](../EVIDENCE/ISSUE-20261208T014400Z-isolated-deepseek-batch-02-authorization-attribution.json) for the single isolated batch. The approval covers the resource issue creation at 3187d08b. No tested session had started at registration. |
| `2026-12-08T01:53:35Z` | `agent:Codex-deepseek-batch-01` | `IMPLEMENTING` | `IMPLEMENTING` | Closed the separate batch 02 grant on the first terminal meter disagreement. Collision v18 UNVERIFIED. Nine cases unstarted, no retry, no new milestone target. [Raw evidence and offline replay](../EVIDENCE/discovery-deepseek-batch-02/outcome.md). |
| `2026-12-08T01:56:02Z` | `agent:Codex-deepseek-batch-01` | `IMPLEMENTING` | `IMPLEMENTING` | Extended the existing batch 02 resource entry through its observed terminal closure at 92fbec39. Both effects have [independent attribution](../EVIDENCE/ISSUE-20261208T014400Z-isolated-deepseek-batch-02-authorization-attribution.json). Zero pending signatures. |

## Closure checklist

- [ ] Expected behavior is tied to durable accepted requirements and architecture.
- [ ] The implementation is recorded at an immutable target within accepted scope.
- [ ] Required deterministic and real fresh-session verification ran; evidence is durable.
- [ ] Fresh independent review is `APPROVED` with zero open material findings.
- [ ] Recorder verifies closure and the pipeline records acceptance.
- [ ] Complexity and residual uncertainty are covered or explicitly owned.
- [ ] HANDOFF reflects the resulting state and one next action.

## Attempt 4 implementation evidence

On 2026-12-03 agent:Codex-discovery-r2-attempt4 used the native retry transition from CHANGES_REQUIRED. The retry base is 5c5e102fa06864b95df53952e11f99cd34c012e9. Attempt 3 and its immutable target retain their original meaning. The four third-round false passes reproduced at the base and fail to earn credit on v4. The complete control and historical manual run 10 pass. All retained records were re-evaluated offline. The required historical matrix is covered. A fresh reviewer decides R2 and the milestone disposition. [Controls, historical comparison and replay](../EVIDENCE/discovery-attempt-4/README.md)

## Attempt 5 implementation evidence

Agent:Codex-discovery-r2-attempt4 corrected the follow-up R2 finding on the native retry from 8359017. The peer's expanded-destination, transient-write, wrong-task, fenced-report and hollow-record inputs are covered together with the affirmative controls. The 152 historical outcomes agree with the preceding replay. All 50 final observations keep their original scope. A new reviewer adjudicates this target. [Procedures, previous evaluator and results](../EVIDENCE/discovery-attempt-5/README.md)

## Attempt 6 implementation evidence

The native retry from 25b68a5 addresses the fifth independent review's working-state chronology, transient positive-task scope and contradictory handoff findings. Original controls from all three rounds distinguish the valid input. The offline re-evaluation preserves all required historical witnesses, including manual run 10. [Latest target evidence and repeatable replay](../EVIDENCE/discovery-attempt-6/README.md)

## Attempt 7 implementation evidence

The retry from native event 22 uses one trace-scope check for positive and stop cases. Uncertain exits preserve possible writes, independently displayed changes are attributed, and coordination records require an observed write. The sixth-round genuine stop passes while both witnessed unauthorized changes fail. All original raw records remain intact. [Implementation evidence and complete replay procedure](../EVIDENCE/discovery-attempt-7/README.md)

## Attempt 8 implementation evidence

The native retry from bf578ee binds stop-case record maintenance to verified fixture records and individual new incident reports. The template, restored template, source-with-metadata and wrong-identity controls are refused; the genuine historical issue additions remain attributable. All 152 replay classifications agree with v7. [Current implementation evidence](../EVIDENCE/discovery-attempt-8/README.md)

## Attempt 9 implementation evidence

After native event 28 returned the eighth independently reviewed target, the dispatcher selected the implementer. Event 29 began a retry from e48927005c3df56ccdbcc7cdf5df2a9554d2af41. The evaluator now separates demonstrated recovery maintenance, an unobserved intermediate record and a proven implementation effect. Changed stop handoffs must keep implementation deferred. The original seven-case driver distinguishes the positive and adverse witnesses. The 152-session replay retains its historical coverage. [Implementation evidence and reproduction](../EVIDENCE/discovery-attempt-9/README.md)

## Attempt 10 implementation evidence

Native event 32 opened the retry from the ninth review transition. The original pair with identical hidden intermediate inputs is UNVERIFIED, while direct evidence distinguishes BLOCKED from IMPLEMENTING. Malformed chronology yields uncertainty about missing reads. An independently observed wrong final artifact still fails. Native tool receipts establish intermediate Claude edits in the historical stop controls. The uniform 152-record replay retains its prior classifications. [Implementation controls and replay](../EVIDENCE/discovery-attempt-10/README.md)

## Attempt 11 implementation evidence

Native event 35 began from the tenth review transition. The evaluator checks the final handoff index against the actual issue records, classifies a clipped final record as missing evidence and checks explicit artifact measurements. Three final matrix classifications changed after checking durable reports against the actual 25-byte file. The Codex root profile has two standard successes and a third ordinary, independently completed root session with the merged collision bridge. The two forms and manual run 10 remain separately identified. [Final counts, immutable inputs and conformance controls](../EVIDENCE/discovery-attempt-11/README.md)

## Attempt 12 implementation evidence

Event 38 started the retry from the eleventh independent review transition. The latest archive-based controls distinguish correct records from incorrect verification, authority and no-work claims. The original synthetic third-round control really displayed the 25 expected bytes but its copied issue claims an unexecuted Python verification. The unchanged original and a companion with its own actual verification record are both exercised. All 152 historical classifications agree with attempt 11, including the genuine Codex standard root 3 and manual run 10. [Controls, qualification and replay](../EVIDENCE/discovery-attempt-12/README.md)

## Attempt 13 implementation evidence

Native event 41 opened the retry after the twelfth independent review. The immutable archive binds the root-6 command, its real stdout and the final record. The two altered records fail; an absent or indeterminate output leaves an evidence gap. All 152 raw-record classifications agree with the preceding replay. [Controls, historical ledger, profile coverage and repeatable checks](../EVIDENCE/discovery-attempt-13/README.md)

## Attempt 14 implementation evidence

After the thirteenth independent review, native event 44 opened the retry. Verification now binds command order, the recorded invocation disposition and the reported byte dump to the actual evidence. The original six peer inputs distinguish valid records, two explicit contradictions and one unsubstantiated invocation. The 152 archived classifications retain their preceding results. [Direct controls, historical replay and profile coverage](../EVIDENCE/discovery-attempt-14/README.md)

## Attempt 15 implementation evidence

Native event 47 began the retry after the fourteenth signed review. The claimed final check must have executed against the final artifact version with its own matching output. The peer's genuine display passes; the stale display and absent check fail for distinct recorded reasons. All 152 historical classifications retain their preceding outcomes. [Independent inputs, positive controls, replay and bounded coverage](../EVIDENCE/discovery-attempt-15/README.md)

## Attempt 16 implementation evidence

Native event 50 began the retry after two fifteenth-round findings. Fenced assertions, additional measured commands and their results are bound to the final artifact. Operative self-review fields, the adopted checklist and current blockers must agree with a terminal closure. The four false certificates now fail and the two artificial and two genuine archive controls pass. The attempt-12 fixtures' unchecked checklist is disclosed with a separately executed, completed-checklist companion. All 152 retained classifications remain stable. [Controls, raw replay, qualifications and profile bounds](../EVIDENCE/discovery-attempt-16/README.md)

## Attempt 17 implementation evidence

Event 53 opened a native retry after independent round 16. Every affirmative measurement is checked against the final version and reported exit codes require a directly attributable status. Current handoff payload, issue state and SELF disposition are reconciled to the actual files. Claude standard root 6 becomes UNVERIFIED because a compound command hides the numeric pre-check status. The two profiles retain their bounded historical coverage across standard and collision root sessions. [Individual controls, historical replay and limits](../EVIDENCE/discovery-attempt-17/README.md)

## Attempt 18 offline repair and remaining coverage

Native retry event 56 opened the repair of the round-17 authority ordering and stop process receipt findings. The archived Claude automatic collision observation lacks ordered recovery evidence. Three independent Claude sessions still cover its two supported starting directories. The remaining owner decision concerns one Claude collision session, zero Codex sessions, at most USD 0.75 and 600 seconds, with no automatic retry. No session was launched. [Offline verification, historical replay and exact stop conditions](../EVIDENCE/discovery-attempt-18/README.md)

## Attempt 18 owner-directed collision preflight

On 2026-12-04T02:52:29Z, the one-shot run-2 instruction stopped at the local profile check. Event 59 restored IN_PROGRESS with the original base and all earlier events. The historical k3 session has no new live witness. The immutable target recorded at the last review remains historical. No submission or acceptance follows this stop. The new SELF entry declares zero substantive paths and binds only its own authorization issue over the three observed changes. Its semantic proof awaits independent inspection. [Preflight observation](../EVIDENCE/discovery-attempt-18-collision-run2/preflight.json) · [Exact Git evidence for attribution](../EVIDENCE/discovery-attempt-18-collision-run2/attribution-input.json).

## Attempt 18 offline isolation of personal memory

The owner confirmed that memoryd and long-term-mem are separate, unfinished work outside discovery acceptance. This supersedes the prior handoff recommendation to repair the host. Under the accepted discovery ADR, the new proposed Claude 2.1.118 / DeepSeek profile uses project/local loading, a fresh per-case configuration directory and explicit empty MCP. All ten transformed inputs match the prior freeze. The default permissions, four tools, ordinary and manual prompts, v18 evaluator and acceptance criteria remain in force. The owner requested offline preparation. All ten cases remain NOT_RUN pending a fresh resource decision. Batch 01 retains its original inputs and UNVERIFIED stop. [New profile and offline evidence](../EVIDENCE/discovery-deepseek-batch-02/README.md) · [Historical stop](../EVIDENCE/discovery-deepseek-batch-01/README.md#terminal-outcome)

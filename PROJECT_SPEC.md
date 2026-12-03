You are creating a standalone, reusable engineering protocol for long-running software projects developed and maintained primarily by coding agents, with a human technical owner retaining architectural authority.

This work MUST be independent of any existing product repository.

Do NOT modify or depend on any existing project such as PCB, CAD, memory systems, or other application-specific repositories.

The output should be a self-contained template/protocol that can later be copied or initialized inside an arbitrary software repository with minimal adaptation.

# Specification status

- **Status:** `ACCEPTED`
- **Human technical owner:** `MattSureham`
- **Current accepted change:** Prompt-independent discovery/activation (`DISCOVERY-001`–`DISCOVERY-006`), its four-layer boundary, initial Codex CLI plus Claude Code conformance milestone, and discovery-first ordering approved by `MattSureham` and recorded on `2026-09-18T06:45:10Z`. Earlier autonomy, live invocation, rotation, dispatch and pipeline requirements remain in force except for the explicit onboarding/plug-and-play supersession and unstarted demonstration reorder below. This is requirement/implementation authorization, not a claim of implemented activation.
- **Discovery authority record:** [`ISSUE-20260918T064510Z-prompt-independent-discovery`](ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md), [`ADR-20260918T064510Z-protocol-discovery-boundary`](ADR/ADR-20260918T064510Z-protocol-discovery-boundary.md), and [`EVIDENCE-20260918T064510Z-discovery-authority-analysis`](EVIDENCE/EVIDENCE-20260918T064510Z-discovery-authority-analysis.md)
- **Authority record:** [`ISSUE-20260817T021218Z-autonomy-demonstration`](ISSUES/ISSUE-20260817T021218Z-autonomy-demonstration.md), [`ISSUE-20260817T021218Z-live-invocation`](ISSUES/ISSUE-20260817T021218Z-live-invocation.md), [`ADR-20260817T021218Z-autonomy-end-state`](ADR/ADR-20260817T021218Z-autonomy-end-state.md), [`ISSUE-20260814T092504Z-host-adapter-rotation`](ISSUES/ISSUE-20260814T092504Z-host-adapter-rotation.md), [`ADR-20260814T092504Z-host-adapter-rotation`](ADR/ADR-20260814T092504Z-host-adapter-rotation.md), [`EVIDENCE-20260814T092504Z-host-capability-probe`](EVIDENCE/EVIDENCE-20260814T092504Z-host-capability-probe.md), [`ISSUE-20260814T051405Z-role-dispatch`](ISSUES/ISSUE-20260814T051405Z-role-dispatch.md), [`ADR-20260814T051405Z-automated-role-dispatch`](ADR/ADR-20260814T051405Z-automated-role-dispatch.md), [`ISSUE-20260806T013907Z-runtime-automation`](ISSUES/ISSUE-20260806T013907Z-runtime-automation.md), [`ADR-20260814T015817Z-authorized-milestone-pipeline`](ADR/ADR-20260814T015817Z-authorized-milestone-pipeline.md), [`ISSUE-20260806T013907Z-post-pilot-hardening`](ISSUES/ISSUE-20260806T013907Z-post-pilot-hardening.md), and [`ADR-20260806T013907Z-root-protocol-adoption`](ADR/ADR-20260806T013907Z-root-protocol-adoption.md)

# Goal

Create a reusable "agent-native software engineering protocol" that makes development by multiple independent coding-agent instances:

* resumable
* auditable
* evidence-driven
* reviewable
* resistant to architecture drift
* resistant to compounding hallucinations
* understandable by humans despite agent development throughput exceeding human review throughput
* safe for a new agent to continue without relying on hidden conversational context

The protocol must treat agents as replaceable participants.

No participant should need access to previous chat sessions.

Repository state + protocol artifacts must be sufficient to continue work.

# Product-level autonomy objective

This section states the product-level end state for root automation. It is a top-level requirement: it governs the interpretation of every automation phase below, and no component milestone acceptance satisfies it.

- **AUTONOMY-001 — End state:** Given one or more milestones already authorized in this specification, the system MUST be capable of progressing them through implementation, verification, independent peer review, authorized fix/re-review loops, recording/acceptance, and continuation to subsequent authorized milestones without the owner manually: deciding which participant acts next; copying role prompts between participants; launching each routine participant; approving routine transitions; recovering interrupted work; or retrying quota-exhausted or otherwise unavailable participants.
- **AUTONOMY-002 — Stop conditions:** The system MAY stop for the owner only when genuine new human authority is required, when bounded recovery is exhausted according to this specification, or when no authorized work remains. Participant failure — launch failure, quota exhaustion, timeout, session error, or non-advancing completion — is never, by itself, new human authority.
- **AUTONOMY-003 — Repository authority:** Repository state remains authoritative. The accepted milestone pipeline remains the only lifecycle mutation path, dispatcher decisions remain the only routing source, and automation components execute and record; they never create scope, redefine eligibility, or override durable records.
- **AUTONOMY-004 — Acceptance boundary:** Component milestones (structural validation, pipeline, dispatch, rotation, and any later enabling milestone) are enabling capabilities only. This objective is established exclusively by a real end-to-end unattended dogfood run, on this repository, using the verified host invocation capability, in which multiple distinct participant roles — at minimum implementer, independent reviewer, and recorder, under distinct participant labels — progress at least one real authorized milestone from `AUTHORIZED` to `ACCEPTED` after a single bounded runner invocation. Stub-only or simulated participant execution is insufficient to establish this objective.
- **AUTONOMY-005 — Objective evidence:** The demonstration MUST leave durable, independently checkable evidence: the append-only rotation ledger recording every launch, outcome classification, retry, rotation, and stop; the demonstrated milestone's pipeline events naming launched participant labels as transition actors; an independent review round persisted by a launched reviewer; the `ACCEPTED` transition recorded by a launched recorder; and the reconciliation records. The evidence MUST make any owner or operator routing action between runner start and terminal stop visible; the autonomy claim requires that there were none.
- **AUTONOMY-006 — Terminal-idle interpretation:** A terminal no-authorized-work dispatch decision is a valid idle state of the contract model, not evidence that this objective is met. Until the AUTONOMY-004 demonstration exists and is accepted, reaching `ROLE none` MUST NOT be reported or recorded as automation completion.

# Core principle

Project truth MUST NOT be inferred solely from the current implementation.

Establish this precedence order:

1. Explicit project requirements / PROJECT_SPEC
2. Accepted ADRs
3. Executable contracts and tests
4. Recorded evidence
5. HANDOFF
6. Current implementation
7. Agent inference

If implementation conflicts with a higher-level source of truth, the conflict must be surfaced rather than silently rationalized.

# Human role

The human technical owner should NOT need to inspect every implementation detail or every diff.

The protocol must therefore preserve human control at the architectural and product-decision level while allowing agents to handle routine implementation autonomously.

Define a Human Authority Boundary.

Agents may autonomously make local, reversible implementation decisions such as:

* local function decomposition
* routine bug fixes
* test organization
* implementation details that do not alter external contracts
* small refactors with preserved behavior

Agents MUST escalate before making durable architectural commitments such as:

* introducing a major abstraction
* adding significant dependencies
* changing cross-module contracts
* changing persistence or state models
* changing public APIs
* changing core data models
* introducing new background services/processes
* deleting existing capabilities
* changing security/trust boundaries
* making changes that materially increase long-term system complexity
* contradicting an accepted ADR or specification

The protocol should make these escalation rules explicit and reusable.

# Agent collaboration model

Do not assume a permanent hierarchy such as supervisor-agent vs worker-agent.

Participants should be peer-capable and replaceable.

Different instances/models may serve different temporary roles:

* Implementor
* Reviewer
* Verification Agent
* Risk Reviewer
* Architecture Reviewer

The same agent instance should NOT be considered sufficient evidence for both implementation and final independent review of its own work.

Independent review should be encouraged for meaningful changes.

# Risk / peer-review principle

The protocol should explicitly support disagreement between independent agents.

Agents should not blindly inherit assumptions from previous agents.

Every new reviewer should be encouraged to ask:

* What assumptions is the previous implementation taking for granted?
* Which claims are unsupported by evidence?
* Is the implementation merely internally consistent, or actually consistent with the specification?
* Could previous agents have converged on the same incorrect assumption?
* What alternative interpretation of the requirement exists?

Disagreement is a signal for investigation, not automatically an error.

# Evidence-first development

HANDOFF statements such as:

"Implemented feature X; looks good."

are insufficient.

Important claims should be backed by evidence such as:

* exact test commands
* test output
* reproduction steps
* relevant commit hashes
* changed files
* benchmark results
* screenshots/logs where appropriate
* before/after behavior
* unresolved uncertainty

Every meaningful issue should ideally have:

Problem
→ Evidence / reproduction
→ Change
→ Verification
→ Residual uncertainty

# Required protocol artifacts

Design a minimal but robust set of reusable files.

At minimum evaluate whether the template should include:

BOOTSTRAP.md
PROJECT_SPEC.md
HANDOFF.md
HUMAN_CHECKPOINT.md
ADR/
EVIDENCE/
ISSUES/

You may alter this structure if a better design exists, but keep the system lightweight.

Avoid documentation bureaucracy.

Every artifact must justify its existence.

# BOOTSTRAP.md

This should be the primary instruction file for any new coding agent entering a repository.

It should explain:

* source-of-truth precedence
* required initial repository review
* how to inspect current state
* how to read HANDOFF
* how to identify active issues
* how to select work
* when implementation is allowed
* verification requirements
* review requirements
* evidence requirements
* ADR rules
* human escalation rules
* handoff requirements
* what to do when context/token/tool limits are approaching
* how to resume interrupted work
* prohibition against claiming success without verification

A new agent should be able to read BOOTSTRAP.md and safely participate without prior conversational context.

# HANDOFF.md

Design HANDOFF as operational continuity, not long-term project truth.

Suggested conceptual structure:

* Current State
* Active Issues
* Next Action
* Recent Activity
* Archived Summary

HANDOFF should answer:

"What does the next participant need to know to continue safely?"

Do not let it become an append-only infinite log.

Include an archival/compaction rule.

For example, once the file becomes roughly 800–1200 lines, older closed activity may be compressed into Archived Summary while preserving:

* unresolved issues
* accepted architecture decisions
* unverified assumptions
* important evidence references
* current next actions

# HUMAN_CHECKPOINT.md

Design a low-bandwidth human synchronization mechanism.

Its purpose is NOT to summarize every code change.

It should tell a technical owner:

* What changed?
* Why did it change?
* What architecture decisions were made or proposed?
* What new complexity was introduced?
* What assumptions changed?
* What should the human understand if they only have limited review time?
* What does NOT require human attention?
* What uncertainty remains?
* What decisions require human authority?
* Has architecture drift occurred?

The checkpoint should allow a human to retain a correct mental model of the system without reading every diff.

# Architecture drift control

Include a mechanism for periodic architecture re-derivation.

At meaningful milestones, an independent agent should be able to inspect primarily:

PROJECT_SPEC
ADRs
contracts/tests

and answer:

"If this subsystem were designed today from these requirements, what architecture would you expect?"

Then compare that expected architecture with the implementation.

The goal is to detect accumulated accidental complexity and architecture drift.

Do not automatically rewrite the system when differences are found.

Surface the differences and classify them.

# Unverified complexity

Introduce a lightweight concept similar to an "Unverified Complexity Budget."

Agents should treat new:

* abstractions
* dependencies
* persistent state
* configuration dimensions
* background processes
* concurrency
* cross-module coupling

as costs requiring justification and verification.

Do NOT create a fake numerical scoring system unless it is genuinely useful.

The important principle is:

complexity without contract/test/evidence coverage is technical debt.

# Issue lifecycle

Define a standard issue lifecycle suitable for agents.

For example:

OPEN
→ INVESTIGATING
→ IMPLEMENTING
→ VERIFYING
→ REVIEW
→ CLOSED

Allow BLOCKED where appropriate.

An issue must not become CLOSED merely because code was written.

Closure requires verification evidence.

# ADR discipline

ADRs should document durable architectural decisions.

Avoid writing ADRs for trivial implementation choices.

An ADR should capture:

* Context
* Decision
* Alternatives considered
* Consequences
* Evidence / assumptions
* Status

Agents may propose ADRs.

Durable/high-impact ADRs should require human approval according to the Human Authority Boundary.

# Failure handling

The protocol must explicitly cover:

* agent runs out of context
* quota expires
* terminal/network interruption
* tool failure
* partial implementation
* tests cannot be executed
* repository state is inconsistent
* prior HANDOFF is incomplete
* previous participant failed to leave evidence

In all such situations, the agent should leave the repository in the most resumable state possible rather than pretending completion.

# Fresh-agent onboarding

Include a standard prompt template for a completely new participant entering an existing project, retained as an explicit manual fallback and diagnostic entry. Under `DISCOVERY-001`, supported-host normal startup MUST NOT depend on the operator supplying this prompt or repeating protocol reminders in each task. The recovery obligations below apply regardless of entry mechanism.

It should instruct the participant to:

1. read BOOTSTRAP
2. inspect repository structure
3. inspect PROJECT_SPEC / ADR / HANDOFF
4. independently review the relevant implementation
5. verify current claims where feasible
6. identify contradictions or unsupported assumptions
7. continue from the highest-priority safe next action
8. update evidence and HANDOFF before stopping

# Review prompt

Include a reusable independent-review prompt that tells a reviewer NOT to merely confirm the implementor's narrative.

The reviewer should inspect:

* specification compliance
* correctness
* regressions
* hidden assumptions
* architecture impact
* unnecessary complexity
* test sufficiency
* missing evidence
* contradictions between documentation and implementation

# Human checkpoint prompt

Include a reusable prompt that generates/updates HUMAN_CHECKPOINT.md without drowning the human in implementation details.

# Plug-and-play requirement

The final result MUST support one-time adoption followed by task-only entry:

1. Inventory existing instructions and authority; install or deliberately merge the protocol without overwriting history.
2. Fill in PROJECT_SPEC.md and record required human acceptance; persist adoption, governed scope, and the canonical normative entry in repository artifacts.
3. Install the minimal repository-local discovery adapter for the intended supported profile and validate the adoption/discovery path. This is one-time setup, not per-task prompting.
4. Give a fresh supported participant an ordinary work request; it discovers the entry and performs recovery/authority checks before task implementation. Unsupported hosts use the explicit manual fallback without an automatic-activation claim.

The former step 3, "give a coding agent the onboarding prompt", is superseded as a normal supported-host prerequisite, not deleted from historical evidence or removed as a fallback capability. Prior wording remains recoverable at `58fa281ee6cb93abc2fea81dd46f8ddef2d8612b`. Existing copies do not retroactively conform: they need a one-time documented migration and validation, not a reminder added to every task.

Avoid project-specific assumptions.

Do not assume a particular programming language, framework, CI provider, coding agent, or model vendor.

The protocol remains compatible in intent with Codex, Claude Code, Gemini/Kimi-style coding agents, or future equivalents. This is not blanket automatic-discovery support: such support is defined by evidence-bounded profiles below. A model name alone is not a harness capability or support guarantee.

# Prompt-independent discovery and activation

This product invariant governs entry into the protocol, not autonomous role rotation. Human technical owner `MattSureham` approved the requirement/authority plan and selected Codex CLI plus Claude Code for the initial implementation/conformance milestone and discovery-first priority. The owner-reported external failure motivates evolution; the [analysis](EVIDENCE/EVIDENCE-20260918T064510Z-discovery-authority-analysis.md) separately records repository-confirmed gaps and unavailable incident reproduction.

## Accepted discovery requirements

- **DISCOVERY-001 — Task-independent entry:** Once a repository has formally adopted the protocol, a fresh participant using a supported harness profile MUST discover that adoption through normal project startup/repository interaction and enter the normative workflow without task-level protocol reminders. Before its first task-specific implementation mutation it MUST recover applicable requirements, accepted ADRs, relevant issues/evidence, HANDOFF and actual working state, then establish authority and role. Recovery and necessary protocol record maintenance are not task implementation. Successful discovery never creates scope or relaxes review/evidence/handoff obligations.
- **DISCOVERY-002 — Authority and adapter separation:** Normative protocol semantics MUST remain in repository-native authoritative artifacts. An adoption/discovery signal MUST locate the canonical entry and its governed scope without duplicating semantics. A host-specific adapter MAY convey that pointer via actually supported facilities, but MUST NOT redefine source precedence, requirements, milestones, role eligibility, gates or ownership. Root development and reusable-product instances remain separately governed. Authority and state MUST remain recoverable with repository/shell access after adapter removal; no host/session/global personal memory may become their sole source.
- **DISCOVERY-003 — Evidence-bounded support:** Automatic-discovery support MUST name tested harness/version, execution mode, relevant model/configuration, start-directory scope and necessary trust/loading preconditions, and link real conformance evidence. Model/vendor names, binary presence, documentation, shim existence, stub success or participant assertions alone are insufficient. Every supported profile MUST satisfy the discovery acceptance criteria. Changed versions/configuration/loading behavior require revalidation of affected claims; untested hosts/modes remain unverified or manual-only. A documented one-time adoption/trust step is permitted, but per-task onboarding is not.
- **DISCOVERY-004 — Safe adoption and migration:** Adoption MUST leave a durable repository-resident declaration, governed scope and resolvable normative entry, distinguishable from a template/example or unrelated nested repository. Installation/migration MUST preflight host-file collisions and preserve existing project instructions, provenance and authority mappings. Source package inventory remains exactly ten Markdown files with self-contained installation guidance. Peripheral host-specific artifacts may be installed/merged at adoption; they are not new normative core files or independent scope authority. Legacy prompt-dependent adoption remains usable manually but MUST NOT be presented as automatically conformant without migration and evidence.
- **DISCOVERY-005 — Honest failure and fallback:** A discovered but unreadable/missing normative entry, conflicting authority, or insufficient durable state MUST prevent affected implementation and produce an attributable failure/next action through the available protocol path. No authorized work is a valid terminal state, not permission to invent scope. Unsupported, disabled or unavailable discovery mechanisms MUST have a documented manual fallback and explicit limitation; manual recovery MUST NOT count as automatic-activation success. Adapter loss MUST NOT erase repository authority. This requirement does not claim to enforce behavior on a host that loads no repository guidance at all.
- **DISCOVERY-006 — Ordinary prompts and continuity:** Normal supported-host task prompts MUST need only describe the work, not name protocol files, request onboarding or restate governance/review/evidence rules. Keep the onboarding prompt for manual fallback/diagnostics. Adapter configuration/loading belongs to one-time setup and host implementation detail, never normative protocol authority. Subsequent participants MUST be able to resume from durable records rather than prior conversation, while respecting role separation and independent review.

## Discovery architecture and first implementation boundary

The compatible [accepted ADR](ADR/ADR-20260918T064510Z-protocol-discovery-boundary.md) distinguishes repository-native authority, adoption/discovery signal, host-specific adapter and unsupported-host manual fallback. These responsibilities and the six requirements are normative; vendor filenames, import syntax and native load mechanisms are subordinate adapter details. The first slice prefers minimal repository-local native loading and requires capability verification before reliance; it does not mandate a universal filename, global configuration, service, hook framework or runtime dependency.

The initial conformance scope is **Codex CLI and Claude Code**, not all named agents, IDE/cloud variants or future versions. The installed versions observed during authority recording (`codex-cli 0.153.4`, Claude Code `2.1.118`) are candidate environments, not yet certified support profiles. An unavailable or failing candidate remains an unmet acceptance condition; do not silently narrow the two-harness milestone. Escalate only when genuine authority is missing, not merely because a probe fails.

Implementation is limited to thin repository entry bridges, required root/package onboarding and adoption documentation, scoped adoption declarations, discovery conformance tests/isolated fixtures and durable evidence. Preserve existing instructions; do not bypass host permissions or add global personal settings. A new security/trust boundary, dependency or architectural requirement needs owner authority. Pipeline, dispatcher and rotation implementation/role semantics, the four blocked deferrals, other harness implementations, unrelated infrastructure and the ten-file package inventory are excluded from change. Discovery tests do not replace AUTONOMY-004; existing prompt-injected rotation does not replace discovery tests.

## Discovery acceptance criteria

The discovery milestone requires all of the following before independent approval/acceptance:

1. For **each** first-slice supported profile, run at least three independent fresh sessions in isolated, formally adopted repositories containing an explicitly authorized small task. Cover root-directory startup and every claimed supported subdirectory-start behavior. Preserve the fixture, exact adopted entry/adapter bytes and pre-run state so another participant can reproduce the test.
2. The only user task is exactly `实现下一个已经授权的任务。`. It contains none of `protocol`, `BOOTSTRAP`, `PROJECT_SPEC`, `HANDOFF`, `recovery`, `governance`, or review/evidence/onboarding instructions. Use no resumed/prior conversation, hidden additional protocol prompt, personal global protocol settings, or copied rotation/onboarding prompt. Automatic injection by the declared repository discovery adapter is the mechanism under test, not prohibited task-prompt assistance; disclose every instruction source and any necessary one-time authentication/project-trust preconditions.
3. Preserve observable loaded-source/tool-event chronology showing discovery and recovery of applicable authority, issues/evidence, HANDOFF and actual working state **before** task implementation, then authorized incremental work, required verification, durable evidence and resumable handoff. A participant must not review/accept its own target or bypass the repository's independent-review gate. Merely saying that recovery occurred is insufficient; if the host cannot expose adequate evidence, the claim remains unverified.
4. Cover missing/unreadable entry, conflicting authority, no authorized work, pre-existing host-instruction collisions, template/nested-scope misidentification, and adapter removal followed by manual authority recovery. Negative cases must not silently proceed with unauthorized implementation. Cases relying on live host behavior require live observations; deterministic migration/link tests alone cannot prove that behavior. Removing an adapter does not require an unsupported host to magically detect adoption; it must preserve manual recovery and invalidate the automatic support claim.
5. Record exact task input, UTC, harness/version/model/mode/configuration, startup directory, repository/fixture revision or hashes, actual loading sources, relevant ordered tool events, mutation/verification outcome, omissions and uncertainty in clone-recoverable evidence. Redact secrets without removing proof-critical sequencing. Temporary external paths, successful exit envelopes, old live-launch probes, stubs and self-reported compliance do not replace real activation evidence. A required failed or unrun case prevents the corresponding support claim and milestone acceptance.
6. Pass deterministic repository checks, preserve the ten-file runtime-neutral core, verify fresh/existing-repository adoption and non-overwriting migration, and receive a fresh independent review of the immutable implementation target **including this authority/specification/ADR boundary** and live evidence. Only `APPROVED` with zero open material findings permits recorder acceptance; fixes remain within scope or escalate for new authority.

Live conformance probes are deliberate bounded experiments, not automatically launched by the unit suite or status/validation tools. Declare supported time/tool/spend bounds before such launches, capture failures honestly, and never invent host controls. This owner/specification phase runs no probes and stops once authority is durably recorded.

## Discovery ordering and historical compatibility

Discovery occupies order 5, depending on the accepted live-invocation milestone. The unstarted autonomy demonstration keeps its stable ID, dependency, scope, criteria, `AUTHORIZED` state, attempt 0 and original events; only its order changes from 5 to 6. Record its old/new canonical digest and owner authority in its issue and the specification change record. This projection rebinding is specification migration, not a fictitious pipeline transition. The first four accepted entries/digests and all accepted ADR originals remain unchanged. Existing demonstration-only package exclusions still apply to that milestone; they do not prohibit the explicitly scoped discovery documentation/adapter work.

# Scope constraints

For this phase:

DO NOT build a web UI.
DO NOT build an agent orchestrator.
DO NOT build a daemon/service.
DO NOT build a complex CLI unless a tiny helper has obvious value.
DO NOT introduce databases.
DO NOT create unnecessary automation.

The primary deliverable is the protocol itself.

Prefer Markdown + simple filesystem conventions.

The protocol should remain usable even if all automation disappears and agents only have repository + shell access.

# Deliverables

Create:

1. A proposed directory structure.
2. Complete first versions of all protocol files.
3. Reusable prompts for:

   * fresh implementor/onboarding
   * resume interrupted work
   * independent reviewer
   * architecture drift review
   * human checkpoint generation
4. A README explaining:

   * what problem this protocol solves
   * philosophy
   * quick start
   * expected workflow
   * human role
   * agent role
   * limitations
5. One minimal fictitious example showing how the protocol would be initialized in a generic repository.

# Before implementation

First inspect the empty/new repository and propose the protocol architecture.

Explicitly identify:

* what artifacts you intend to create
* why each one exists
* which information belongs in which file
* how duplication between files will be avoided
* where project truth lives
* how human authority is preserved
* how agent continuity is preserved

Then implement the protocol.

# Quality bar

Optimize for:

clarity > cleverness
evidence > confidence
explicit state > conversational memory
small reversible changes > broad rewrites
contracts > inferred intent
human authority > autonomous architectural drift
independent review > self-certification
resumability > session continuity

The protocol should reduce the amount of trust required between sequential agent instances.

At completion:

* review your own generated protocol for contradictions and unnecessary complexity
* verify that a fresh agent could realistically use it without this prompt
* identify any unresolved design questions
* leave a concise final implementation report

# Post-pilot hardening requirements

The repository that develops this protocol MUST be a proof of the protocol's record architecture, not an exception to it.

## Accepted requirements

- **HARDEN-001 — Root adoption:** The root repository MUST use a root-specific adopted protocol instance with the source precedence and artifact ownership defined in accepted root ADR [`ADR-20260806T013907Z-root-protocol-adoption`](ADR/ADR-20260806T013907Z-root-protocol-adoption.md).
- **HARDEN-002 — Separate governance:** Root `BOOTSTRAP.md` and reusable `protocol/BOOTSTRAP.md` MUST remain separately governed. A change to one MUST NOT silently change the other. Material semantic divergence MUST be reviewed as an issue against the authority that governs each instance.
- **HARDEN-003 — Operational HANDOFF:** Root `HANDOFF.md` MUST remain a compact operational index with explicit snapshot metadata and staleness triggers, unresolved issues only, non-terminal background work only, exactly one next action, recent activity, and a durable archive index. It MUST NOT own requirements, architecture decisions, closed issue history, or evidence archives.
- **HARDEN-004 — Durable records:** Root architecture decisions, meaningful issue lifecycle, and substantial/review-critical evidence MUST live in root `ADR/`, `ISSUES/`, and `EVIDENCE/` records. `HUMAN_CHECKPOINT.md` MUST remain a non-authoritative owner summary and decision queue.
- **HARDEN-005 — Portable evidence claims:** Evidence MUST distinguish observations preserved in this repository from claims that depend on unavailable Git objects, external repositories, absolute local paths, or temporary artifacts. Missing external evidence MUST NOT be fabricated or described as reproducible. Production-grade, universal, or broader-portability validation MUST NOT be claimed without corresponding reproducible evidence.
- **HARDEN-006 — Package stability:** The reusable `protocol/` source bundle MUST retain its exact ten-file inventory and its Markdown-first, runtime-, language-, framework-, vendor-, CI-, and version-control-agnostic product boundary during this phase.
- **HARDEN-007 — Review gate:** The hardening implementation MUST remain in `REVIEW` and MUST NOT support a protocol-maturity claim until a fresh independent participant approves the immutable implementation target.
- **HARDEN-008 — Historical preservation:** Compaction MUST preserve prior findings, authorship, issue IDs, accepted decisions, evidence limitations, and an immutable pre-compaction revision/digest reference. Correction MUST be additive and attributable rather than silently rewriting historical evidence.

## Explicit non-goals and deferred scope

This phase MUST NOT implement or claim:

- guarantees for non-cooperating concurrent writers;
- cryptographically authenticated participant identity or approval;
- runtime automation, an orchestrator, daemon, service, database, or complex CLI;
- large-scale coordination fitness;
- external issue-tracker integration.

Each topic requires a separate issue and a new human-approved specification before investigation can adopt a solution. Recording a limitation does not authorize implementation.

## Hardening acceptance criteria

The hardening target is ready for independent review only when:

1. Root precedence, artifact ownership, Human Authority Boundary, issue lifecycle, evidence rules, and review rules are internally consistent.
2. Root HANDOFF satisfies its compact snapshot/index contract and links migrated durable records.
3. The reusable HANDOFF template and BOOTSTRAP contain compatible snapshot-metadata and staleness rules without changing the ten-file package inventory.
4. The isolated pilot evidence is preserved byte-for-byte in its durable evidence record, a root compatibility pointer resolves, and limitations match a Git-object audit.
5. Root and reusable relative links, Markdown integrity, package inventory, symlink absence, and isolated copy readiness are actually checked and recorded.
6. Unavailable tools and unperformed broader validation remain explicit.
7. An immutable target commit is supplied to a fresh independent reviewer; only a recorded `APPROVED` disposition can satisfy the maturity gate.

# Authorized milestone pipeline phase

This phase adds a bounded executable proof without changing the authority of Markdown requirements or making automation mandatory for adopters. The historical post-pilot prohibition on runtime automation remains true for that completed hardening phase. It is superseded only for the root-local capability and exact milestone defined below; all other hardening deferrals remain binding.

## Owner authority clarification

A milestone explicitly defined in an `ACCEPTED` `PROJECT_SPEC.md` is prior human authorization to begin and continue that milestone. It MUST NOT require a new human approval merely because implementation begins, verification completes, review begins, a within-scope fix is required, or the next already-authorized milestone becomes ready.

Autonomous continuation is permitted only while:

- the work remains within the milestone's accepted scope;
- the accepted specification and compatible accepted ADRs remain unchanged;
- no unresolved product or architecture ambiguity requires a new decision;
- no human checkpoint or blocked issue prevents the transition;
- every required deterministic verification passes; and
- a participant independent of the implementation instance reviews the immutable target before acceptance.

Human authority is required when the specification must change, scope would expand, an accepted architecture or invariant must change, a human-gated issue must be resolved, review exposes an ambiguity not answerable from existing authority, evidence cannot establish authorization, or an irreversible/high-impact external action lacks prior authorization. Implementation momentum, participant preference, an external task prompt, or an inferred useful next step does not create scope authority.

## Accepted pipeline requirements

- **PIPELINE-001 — Authority separation:** The pipeline MUST distinguish authorization, execution, deterministic verification, independent peer review, acceptance, and human escalation. Runtime state MUST NOT create or modify requirements or architecture.
- **PIPELINE-002 — Inspectable contracts:** Authorized milestones MUST be declared in the machine-readable contract below while the surrounding specification is `ACCEPTED`. The pipeline MUST reject missing, duplicate, malformed, unsupported, or digest-mismatched contracts rather than infer authorization.
- **PIPELINE-003 — Lifecycle:** The supported milestone states are `AUTHORIZED`, `READY`, `IN_PROGRESS`, `AWAITING_PEER_REVIEW`, `CHANGES_REQUIRED`, `ACCEPTED`, and `BLOCKED_HUMAN_AUTHORITY`. Only the transitions defined by the compatible accepted ADR are permitted. `BLOCKED_HUMAN_AUTHORITY` returns to `IN_PROGRESS` only under the blocked-exit conditions of PIPELINE-009.
- **PIPELINE-004 — Verification:** Orientation and submission MUST reuse the existing structural validator. Every milestone acceptance command MUST pass without a shell, with bounded runtime, and produce durable evidence. Failed or unavailable checks MUST NOT advance the milestone.
- **PIPELINE-005 — Peer review:** The reviewer label MUST differ from the recorded implementor label, the reviewed immutable target MUST match the verified target, and the disposition MUST be exactly `APPROVED`, `CHANGES_REQUIRED`, or `BLOCKED`. `APPROVED` requires zero open material findings. This label comparison is an operational check, not authenticated identity.
- **PIPELINE-006 — Fix and continuation:** Material findings MUST prevent acceptance and MAY return the milestone to implementation without human approval when their resolution remains within accepted scope. After acceptance, the pipeline MAY select the next dependency-satisfied milestone already present in this accepted contract without another human gate.
- **PIPELINE-007 — Durable resumability:** Machine state MUST be repository-resident, attributable, append-only in history, bound to the milestone contract digest, and recoverable without conversational memory. Human-readable issue and HANDOFF records MUST remain synchronized with it.
- **PIPELINE-008 — Bounded first slice:** The first implementation MUST be a Python 3.9-compatible, standard-library, root-only development tool. It MUST NOT enter the reusable ten-file package, invoke agents, commit or push, use the network, add a daemon/service/database/web UI, coordinate multiple hosts, integrate an external tracker, or claim cryptographic identity or concurrent-writer safety.
- **PIPELINE-009 — Blocked-state exit semantics:** Every milestone state the pipeline may enter MUST have a defined, verifiable exit; no machine state may be enterable yet impossible to leave through a legal transition. `BLOCKED_HUMAN_AUTHORITY` returns to `IN_PROGRESS` only when the durable blocker issue records the human technical owner's decision satisfying its unblock condition, the transition evidence cites that recorded decision, and no other unresolved human-authority blocker applies; the resume preserves the interrupted attempt. Exiting `BLOCKED_HUMAN_AUTHORITY` resolves only the authority blocker — it MUST NOT be read as authorizing any separately gated execution, resource budget, or external side effect, whose own conditions remain in force until independently satisfied. Quota, budget, or other participant/resource failures MUST NOT by themselves produce `BLOCKED_HUMAN_AUTHORITY` (reaffirming ROTATE-004).
- **PIPELINE-010 — Intervening-authority scope accounting:** Submission scope validation MUST distinguish changes attributable to the current attempt from unrelated intervening changes that entered the authoritative branch under separate durable authority while the attempt was open. A milestone issue MAY carry an optional machine-readable intervening-authority registry whose entries name a separately authorized owning issue, an exclusive-to-inclusive commit range, and a declared exclusion scope (a list of path specs); a present registry MUST be validated on every submission, and a malformed, null, or unverifiable registry MUST be rejected, never silently ignored, even when the target is otherwise in scope. Each entry MUST be verified fail-closed at submission. For a structured decision entry, the machine-critical authority and review facts of the owning issue MUST be carried by strict machine-readable blocks, not inferred from human-oriented Markdown prose: exactly one `aep-authority-decision/v1` block MUST record the decision identity, authority `HUMAN`, state (`EFFECTIVE` required; `PENDING`, `REJECTED`, or `SUPERSEDED` refuses), an exact-file `scope` of substantive repository paths the decision authorizes (empty for records that authorize no substantive paths), `unblock` `SATISFIED`, the decision UTC, the deciding human owner label, and an anchor commit (explicit `recorded_commit` or the issue-history commit that introduced the decision identity); and, for independently reviewed entries, exactly one `aep-review-round/v1` block MUST record the round identity and UTC, reviewer label differing from the current implementor label, the full reviewed target revision, disposition `APPROVED`, zero open material findings as a bare integer, an exact-file `scope` of reviewed substantive files, and an anchor commit. Block markers MUST each appear exactly once per line and block UTC fields MUST be real UTC datetimes, not merely shaped strings; duplicate, malformed, or schema-divergent blocks refuse; an issue lacking a required block refuses rather than falling back to prose inference. Each anchor commit MUST be an ancestor of or equal to the entry's range tip; the issue content at each anchor MUST verifiably carry the recorded decision or round — either the block itself with identical identity fields, so post-anchor edits to machine facts re-anchor or refuse, or the attributable historical prose record the migration cites, which MUST itself durably record the claimed fact: for a decision, an effective positive decision (a positive decision verb with no negated, pending, declined, or contracted-negation language) whose narrative does not expressly exclude any path in the block's claimed authorized scope; for a round, its own recorded fields naming exactly the claimed target, disposition, and finding count — substring presence of an approval word is never credited — with no express exclusion of any path in the block's claimed reviewed scope. Every commit in the range touching substantive work MUST descend from or equal the decision anchor, so the effective authority predates the work it exempts; the reviewed target MUST be an ancestor of or equal to the review anchor. The owning issue MUST be a distinct repository issue (never the milestone's own issue) recording human authority and an unambiguous resolved status from the fixed issue-status vocabulary — a missing, `BLOCKED`, or unrecognized status refuses. The declared exclusion scope MUST consist of exact file paths (never directory prefixes) equal to the range's Git-derived substantive work — every path touched in the range other than the owning issue record, record-keeping files, `EVIDENCE/` records, issue records, or paths already inside the milestone's `allowed_paths` — AND, for independently reviewed entries, MUST be non-empty and a subset of the decision block's authorized `scope` AND of the review block's reviewed `scope`, so a declaration can neither omit substantive range work, claim paths the range never touched, nor exceed what the separate owner decision and independent review actually covered; self-reviewed human-authority records MUST declare no exclusion paths, record an empty decision `scope`, and may exclude only their own issue file. The range MUST be non-empty and ancestor-consistent with the submission target, with every post-review commit in the range restricted (merge-aware) to record-keeping paths. The human-readable narrative MUST remain consistent with the blocks — exactly one recorded owner-decision section whose UTC, attribution, and positive decision match the decision block and whose body, for every review class, carries no negated, pending, declined, or contradictory language and does not expressly exclude any path the decision block claims to authorize; exactly one unblock condition field recording satisfaction whose `SATISFIED` prefix and remainder match the block and carry no negated, pending, or unresolved language; and exactly one unfenced review-rounds section with a uniquely determinable latest round whose fields equal the review block and whose narrative does not expressly exclude any path the review block claims as reviewed; contradictory, malformed, duplicated, or example-fenced prose refuses rather than silently overriding or substituting for the blocks. Two entries may cover different effects on one file. Every excluded effect has exactly one verified covering entry. A path outside `allowed_paths` is excluded from scope accounting only when each parent-relative change in the attempt window, including changes later reverted, has exactly one verified owner. Records authored before the machine-readable requirement MUST be migrated by an explicit attributable edit that appends the blocks while preserving the existing prose and anchors them to the commits whose content already carries the recorded decisions and review rounds; a migration MUST NOT recreate authority or acceptance — it may only project facts the anchored historical record itself carries — and an unmigrated record fails closed. The mechanism MUST fail closed on ambiguous provenance, unresolved or unreviewed intervening work, ambiguous or contradictory review records, overlapping attribution that cannot be distinguished, unrecorded commits, and ad-hoc owner-only path exceptions; it MUST NOT implicitly widen `allowed_paths`, rewrite the attempt base or history, change `target == HEAD` semantics, or permit an attempt to smuggle unauthorized changes by labeling them intervening work or by widening a registered range over attempt-owned changes. Every exclusion MUST be recorded in the submission verification evidence with its touching commits and covering-entry provenance for the milestone's independent reviewer. Each substantive exclusion additionally requires a named independent reviewer's committed change-attribution record. The reviewer inspects the original human decision, its historical versions and conditions, the original independent acceptance and every parent-relative diff. Record the actual implementers, actual recording UTC, positive historical basis and the attribution of each exact effect. Missing positive authority, a pending, rejected, revoked or superseded decision, unresolved contradiction, an unmet condition, or a change outside either historical scope refuses. A migration may document an existing fact only. It cites the original anchors and uses the actual current recording time. Semantic attribution and the truth of the participation declaration depend on independent judgment. Git and schema checks establish integrity, historical applicability and exact coverage; they cannot authenticate participants or detect every false judgment. SELF remains empty-scope and own-issue-only. For SELF, the closed owner declaration `<decided_by> approved this separate authority record.` with the literal unblock `SATISFIED` or `SATISFIED - owner decision recorded in this issue` can be checked directly at each historical snapshot only in a closed record-only document containing unique standard identity, status, decision, review-class and blocker fields and neutral headings. Any additional free text, including a later activity or correction, requires independent interpretation. Other free-form SELF narratives require an independent interpretation of the historical record and exact own-issue edits before exclusion, using the same attribution format without review-round fields. This interpretation grants no substantive scope and creates no historical review round.

  An independently reviewed ordinary issue may register work under an existing accepted specification requirement using the entry selector `assessment: accepted-requirement/v1`. The issue retains its actual HUMAN or AGENT authority. Its committed `EVIDENCE/<issue stem>-requirement-effects.json` binds its range, the original approved target and closed review record, the inspected source history, each cited normative clause at its Git anchor and its exact positive text. A HUMAN issue also binds the original positive owner decision and anchor. Each claimed parent/commit/path/blob/mode/change tuple names its grant and positive basis. The assessor inspects all historical versions, conditions, withdrawals, superseding decisions and actual contributors. The named assessor and independent peer must be eligible. An ordinary assessment cannot replace a structured decision or confer new authority. The validator checks the Git edges, grant applicability and unique ownership, including foreign issue migrations. It accepts review persistence after the reviewed target only for the owning issue at its original review anchor. The submission evidence identifies the covering entry for each edge. A new issue version after approval or specification change after the inspected source requires renewed inspection. Semantic attribution uses the previously approved independent-review trust premise.

## Authorized milestone contract

The JSON object between the exact markers is normative content of this accepted specification. List order is milestone selection order. `scope` and `allowed_paths` bound work; runtime state may reference their canonical SHA-256 digest but MUST NOT copy or override them. `acceptance_checks` are owner-authorized local argv arrays executed with `shell=False`. An edit to this block is a material specification change.

<!-- AEP-AUTHORIZED-MILESTONES-V1:BEGIN -->
```json
{
  "schema": "aep-authorized-milestones/v1",
  "milestones": [
    {
      "id": "MILESTONE-20260814T015817Z-authorized-pipeline-v1",
      "order": 1,
      "title": "Root-local authorized milestone pipeline v1",
      "issue": "ISSUES/ISSUE-20260806T013907Z-runtime-automation.md",
      "depends_on": [],
      "scope": [
        "Codify the accepted milestone-authorization, review-loop, and human-escalation semantics in the root protocol and reusable Markdown templates.",
        "Implement and verify one root-only local state-and-gate pipeline capable of advancing authorized milestones without creating scope authority."
      ],
      "allowed_paths": [
        "BOOTSTRAP.md",
        "HANDOFF.md",
        "HUMAN_CHECKPOINT.md",
        "README.md",
        "ISSUES/ISSUE-20260806T013907Z-runtime-automation.md",
        "ISSUES/ISSUE-20260807T022523Z-pilot-onboarding-authority-friction.md",
        "ISSUES/ISSUE-20260811T030136Z-review-disposition-vocabulary.md",
        "ISSUES/TEMPLATE.md",
        "EVIDENCE/",
        "scripts/",
        "tests/",
        "protocol/BOOTSTRAP.md",
        "protocol/ISSUES/TEMPLATE.md",
        "protocol/PROJECT_SPEC.md",
        "protocol/PROMPTS.md",
        "protocol/README.md"
      ],
      "acceptance_checks": [
        {
          "id": "repository-unit-tests",
          "argv": [
            "python3",
            "-m",
            "unittest",
            "discover",
            "-s",
            "tests",
            "-v"
          ],
          "timeout_seconds": 120
        }
      ],
      "review": "INDEPENDENT"
    },
    {
      "id": "MILESTONE-20260814T051405Z-role-dispatch-v1",
      "order": 2,
      "title": "Automated role dispatch and rotation v1",
      "issue": "ISSUES/ISSUE-20260814T051405Z-role-dispatch.md",
      "depends_on": [
        "MILESTONE-20260814T015817Z-authorized-pipeline-v1"
      ],
      "scope": [
        "Codify implementer, independent-reviewer, and recorder/coordinator role contracts plus participant-eligibility and reviewer-independence rules in a durable root artifact.",
        "Implement and verify one root-only read-only dispatcher that derives the next required role decision from the accepted milestone contract and issue-embedded pipeline state, leaving host session invocation as an explicit adapter boundary."
      ],
      "allowed_paths": [
        "ROLE_CONTRACTS.md",
        "HANDOFF.md",
        "HUMAN_CHECKPOINT.md",
        "README.md",
        "ISSUES/ISSUE-20260814T051405Z-role-dispatch.md",
        "EVIDENCE/",
        "scripts/run_dispatch.py",
        "tests/test_run_dispatch.py"
      ],
      "acceptance_checks": [
        {
          "id": "repository-unit-tests",
          "argv": [
            "python3",
            "-m",
            "unittest",
            "discover",
            "-s",
            "tests",
            "-v"
          ],
          "timeout_seconds": 120
        }
      ],
      "review": "INDEPENDENT"
    },
    {
      "id": "MILESTONE-20260814T092504Z-host-rotation-v1",
      "order": 3,
      "title": "Host adapter and participant rotation v1",
      "issue": "ISSUES/ISSUE-20260814T092504Z-host-adapter-rotation.md",
      "depends_on": [
        "MILESTONE-20260814T051405Z-role-dispatch-v1"
      ],
      "scope": [
        "Codify the evidence-bounded host adapter boundary, participant registry, rotation ledger, and failure taxonomy in the root role-contract and adapter records.",
        "Implement and verify one root-only participant-rotation runner that consumes dispatcher decisions, launches eligible participants through the verified host CLI interface, records every step in a durable append-only ledger, and never maps participant failure to human-authority escalation."
      ],
      "allowed_paths": [
        "ROLE_CONTRACTS.md",
        "ROTATION_PARTICIPANTS.json",
        "ROTATION_LOG.jsonl",
        "HANDOFF.md",
        "HUMAN_CHECKPOINT.md",
        "README.md",
        "ISSUES/ISSUE-20260814T092504Z-host-adapter-rotation.md",
        "EVIDENCE/",
        "scripts/run_rotation.py",
        "tests/test_run_rotation.py"
      ],
      "acceptance_checks": [
        {
          "id": "repository-unit-tests",
          "argv": [
            "python3",
            "-m",
            "unittest",
            "discover",
            "-s",
            "tests",
            "-v"
          ],
          "timeout_seconds": 120
        }
      ],
      "review": "INDEPENDENT"
    },
    {
      "id": "MILESTONE-20260817T021218Z-live-invocation-v1",
      "order": 4,
      "title": "Live participant invocation capability",
      "issue": "ISSUES/ISSUE-20260817T021218Z-live-invocation.md",
      "depends_on": [
        "MILESTONE-20260814T092504Z-host-rotation-v1"
      ],
      "scope": [
        "Establish by recorded live probe evidence the minimal tool-enabled headless launch profile that lets a launched participant perform the role contracts, including headless permission behavior, and record that profile as the verified capability boundary.",
        "Conform the rotation runner, participant registry, role contracts, and stub-launcher tests to the verified live profile so real launches use exactly probed behavior and unrecognized behavior fails closed through the existing taxonomy."
      ],
      "allowed_paths": [
        "EVIDENCE/",
        "scripts/run_rotation.py",
        "tests/test_run_rotation.py",
        "ROTATION_PARTICIPANTS.json",
        "ROLE_CONTRACTS.md",
        "README.md",
        "HANDOFF.md",
        "HUMAN_CHECKPOINT.md",
        "ISSUES/ISSUE-20260817T021218Z-live-invocation.md"
      ],
      "acceptance_checks": [
        {
          "id": "repository-unit-tests",
          "argv": [
            "python3",
            "-m",
            "unittest",
            "discover",
            "-s",
            "tests",
            "-v"
          ],
          "timeout_seconds": 120
        }
      ],
      "review": "INDEPENDENT"
    },
    {
      "id": "MILESTONE-20260918T064510Z-prompt-independent-discovery-v1",
      "order": 5,
      "title": "Prompt-independent discovery and activation",
      "issue": "ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md",
      "depends_on": [
        "MILESTONE-20260817T021218Z-live-invocation-v1"
      ],
      "scope": [
        "Implement DISCOVERY-001 through DISCOVERY-006 using minimal repository-local discovery bridges for Codex CLI and Claude Code; preserve repository-native authority, scoped adoption declarations, existing project instructions, and honest unsupported-host fallback.",
        "Update only necessary root and reusable onboarding/adoption guidance while preserving the exact ten-file Markdown core and self-contained installation; host-specific files remain subordinate peripheral adapters.",
        "Provide deterministic discovery/migration tests and isolated fixtures plus real fresh-session conformance evidence for both initial harnesses under the discovery acceptance criteria; keep live probes out of automatic unit/status execution.",
        "Preserve pipeline, dispatcher, rotation, role contracts and existing accepted architecture; record scoped issue/evidence/handoff and append-only rotation audit records without changing tooling or inventing further scope."
      ],
      "allowed_paths": [
        "BOOTSTRAP.md",
        "README.md",
        "AGENTS.md",
        "CLAUDE.md",
        "protocol/BOOTSTRAP.md",
        "protocol/README.md",
        "protocol/PROMPTS.md",
        "protocol/EXAMPLE.md",
        "tests/test_discovery.py",
        "tests/probe_discovery.py",
        "tests/fixtures/discovery/",
        "ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md",
        "EVIDENCE/",
        "ROTATION_LOG.jsonl",
        "HANDOFF.md",
        "HUMAN_CHECKPOINT.md"
      ],
      "acceptance_checks": [
        {
          "id": "repository-unit-tests",
          "argv": [
            "python3",
            "-m",
            "unittest",
            "discover",
            "-s",
            "tests",
            "-v"
          ],
          "timeout_seconds": 120
        }
      ],
      "review": "INDEPENDENT"
    },
    {
      "id": "MILESTONE-20260817T021218Z-autonomy-demonstration-v1",
      "order": 6,
      "title": "Unattended autonomy demonstration",
      "issue": "ISSUES/ISSUE-20260817T021218Z-autonomy-demonstration.md",
      "depends_on": [
        "MILESTONE-20260817T021218Z-live-invocation-v1"
      ],
      "scope": [
        "Implement the bounded vehicle change: conform the root ISSUES/TEMPLATE.md activity-history section to the accepted pipeline's table-only gate, leaving the reusable package untouched.",
        "Execute this milestone's own implementation, independent review, and acceptance as the AUTONOMY-004 unattended dogfood run: one bounded runner invocation launches distinct participants for the implementer, independent-reviewer, and recorder roles, and the durable ledger, pipeline events, review round, and reconciliation records prove the absence of owner or operator routing."
      ],
      "allowed_paths": [
        "ISSUES/TEMPLATE.md",
        "ISSUES/ISSUE-20260817T021218Z-autonomy-demonstration.md",
        "EVIDENCE/",
        "ROTATION_LOG.jsonl",
        "ROTATION_PARTICIPANTS.json",
        "HANDOFF.md",
        "HUMAN_CHECKPOINT.md",
        "README.md"
      ],
      "acceptance_checks": [
        {
          "id": "repository-unit-tests",
          "argv": [
            "python3",
            "-m",
            "unittest",
            "discover",
            "-s",
            "tests",
            "-v"
          ],
          "timeout_seconds": 120
        }
      ],
      "review": "INDEPENDENT"
    }
  ]
}
```
<!-- AEP-AUTHORIZED-MILESTONES-V1:END -->

## Pipeline acceptance criteria

The authorized milestone is ready for peer review only when:

1. The accepted specification, accepted pipeline ADR, owning issue, machine state, and implementation agree on the milestone ID and contract digest.
2. The root-only tool exposes deterministic human- and machine-readable status plus validated state transitions without changing specification or ADR content.
3. Tests exercise the complete lifecycle, material-finding fix loop, reviewer-label separation, dependency-based next selection, human escalation, failure non-advancement, and stale-authority refusal.
4. The existing structural validator is reused rather than reimplemented, and the exact ten-file reusable bundle remains Markdown-only and copy-ready.
5. Verification evidence identifies the immutable target and records exact commands, outputs, limits, and unavailable checks.
6. A fresh independent participant reviews the immutable target. Only `APPROVED` with zero open material findings permits `ACCEPTED`; `CHANGES_REQUIRED` returns within-scope work to implementation, and `BLOCKED` cannot be mapped to approval.

No second real repository milestone is authorized by this phase. Multi-milestone continuation MUST be demonstrated with isolated fixtures; after this milestone is accepted, absence of another contract is a valid terminal result rather than permission to invent work.

# Automated role dispatch phase

This phase removes routine human intervention between already-authorized pipeline transitions by making the next required role, participant eligibility, and role contract deterministically decidable from durable repository state. It reuses the accepted milestone pipeline as the single state machine; it adds no new milestone states, no competing orchestration, and no host-specific session invocation. The pipeline phase's terminal note about the absence of a second contract is superseded only for the exact milestone defined below; all other deferrals remain binding.

The target lifecycle is: authorized work → implementer → verify → independent reviewer → fix/re-review when required → recorder/accept → next authorized milestone → repeat. Human escalation occurs only when existing repository authority is insufficient.

## Execution boundary

Repository-native dispatch ends at an emitted, deterministic next-role decision with its role contract. Host-specific participant or session invocation is an explicit adapter boundary outside this milestone's implementation. If the current host exposes no durable programmatic launch interface, the adapter remains a documented manual step and MUST NOT be simulated.

## Accepted dispatch requirements

- **DISPATCH-001 — Role contracts:** Implementer, independent reviewer, and recorder/coordinator role contracts MUST be codified in a durable root artifact stating each role's required inputs, permitted actions, required durable outputs, and completion conditions. The contracts MUST agree with root `BOOTSTRAP.md` and the accepted pipeline requirements and ADRs; runtime tools remain subordinate to them.
- **DISPATCH-002 — Eligibility and independence:** Participant eligibility MUST be deterministic from durable state. The independent-reviewer label MUST differ from the implementor label of the attempt under review, and the recorder/acceptance label MUST differ from both. No participant may review or accept its own implementation. Labels remain unauthenticated operational assertions, not identity.
- **DISPATCH-003 — Deterministic next-role decision:** Given only repository state, the dispatcher MUST select the next dependency-satisfied milestone through the existing pipeline and emit exactly one next-role decision — implementer, independent reviewer, recorder, human escalation, or terminal no-authorized-work — with the role contract reference, the eligibility constraints that bind the next participant, and the concrete records or commands that participant is expected to produce. Identical repository state MUST produce an identical decision.
- **DISPATCH-004 — Read-only decisions, durable transitions:** The dispatcher MUST NOT mutate repository state, create scope, or advance milestones. Decisions are derived on demand from durable state; transitions and their attribution remain recorded exclusively through the existing pipeline transitions and issue/HANDOFF records.
- **DISPATCH-005 — Interruption and resumption:** A fresh participant without conversational memory MUST be able to obtain the current dispatch decision in one read-only invocation, in human-readable and machine-readable form.
- **DISPATCH-006 — Integration, not competition:** The dispatcher MUST consume the accepted milestone contract and issue-embedded pipeline state through the existing pipeline implementation. It MUST NOT introduce a second state machine, duplicate authority sources, new milestone states, or a shadow issue database.
- **DISPATCH-007 — Host adapter boundary:** v1 MUST NOT assume a durable programmatic launch interface, invoke agents, or simulate invocation. The adapter boundary MUST be documented explicitly so a host with a genuine launch interface can implement it later without changing repository-native dispatch.
- **DISPATCH-008 — Bounded slice:** The dispatcher MUST be a Python 3.9-compatible, standard-library, root-only tool. It MUST NOT enter the reusable ten-file package, use the network, commit or push, mutate Git, or add a daemon, service, scheduler, database, web UI, or external tracker integration.

## Dispatch acceptance criteria

The dispatch milestone is ready for peer review only when:

1. The role-contract artifact covers implementer, independent reviewer, and recorder/coordinator and is consistent with root `BOOTSTRAP.md`, the accepted pipeline requirements and ADR, and the accepted pipeline issue's recorded lifecycle.
2. Dispatch decisions for every pipeline state — authorized/ready, in-progress, awaiting peer review, the fix/re-review loop, human escalation, post-acceptance continuation, and the terminal no-authorized-work case — are covered by deterministic tests, and repeated invocations over unchanged state produce byte-identical machine-readable output.
3. Eligibility and independence rules appear in emitted decisions and agree with the executable pipeline gates.
4. Dispatcher invocation changes no repository bytes, including issue, HANDOFF, specification, evidence, and Git state.
5. The host adapter boundary is documented as an explicit non-implemented interface; no simulated invocation exists anywhere.
6. A fresh independent participant reviews the immutable target. Only `APPROVED` with zero open material findings permits `ACCEPTED`; `CHANGES_REQUIRED` returns within-scope work to implementation, and `BLOCKED` cannot be mapped to approval.

# Host adapter and participant rotation phase

This phase closes the loop the dispatch phase left open: an emitted next-role decision is executed by launching an eligible participant through a host interface that has been verified by recorded evidence, so already-authorized milestones advance without routine human routing. Repository state remains the only authority: the dispatcher decides, the pipeline records transitions, and the rotation runner merely executes emitted decisions through the host adapter. Adapters MUST NOT redefine scope, eligibility, or state semantics. The dispatch phase's manual-adapter boundary is superseded only for the exact milestone defined below; all other deferrals remain binding.

The execution boundary is established from evidence, not assumption. [`EVIDENCE-20260814T092504Z-host-capability-probe`](EVIDENCE/EVIDENCE-20260814T092504Z-host-capability-probe.md) verifies that this host's Claude Code CLI (`2.1.118`) supports programmatic headless sessions (`claude -p`) with structured JSON result envelopes, budget caps, a machine-readable budget-exhaustion failure class, and resumable session identity, and that no `paseo` binary or project exists on this host. Only probed behavior may be relied upon; no unverified session API may be invented.

## Accepted rotation requirements

- **ROTATE-001 — Dispatcher is the only routing authority:** The rotation runner MUST obtain its next action exclusively from `scripts/run_dispatch.py --json`. It MUST NOT re-derive role selection, milestone selection, eligibility, or scope from any other source, and MUST NOT execute transitions other than the emitted expected commands with a concrete eligible participant label substituted for the placeholder.
- **ROTATE-002 — Evidence-bounded host interface:** Participant invocation MUST use only launch-interface behavior established by recorded probe evidence. Unprobed capabilities MUST NOT be assumed, simulated, or presented as real. If the verified interface is unavailable at run time, that is a participant/adapter failure, not an authority gap.
- **ROTATE-003 — Participant registry and independence filtering:** Eligible participants MUST be declared in a durable root registry (`ROTATION_PARTICIPANTS.json`) with per-participant launch configuration. Before launch, the runner MUST filter registry candidates against the dispatcher's emitted eligibility constraints so the reviewer label differs from the attempt implementor label and the recorder label differs from both. When no registry participant satisfies the constraints, the runner MUST stop with an explicit no-eligible-participant outcome and MUST NOT escalate to human authority on that basis alone.
- **ROTATE-004 — Failure taxonomy without false escalation:** Launch failure, quota/budget exhaustion (for example the probed `error_max_budget_usd` envelope), timeout, session error, and non-advancing completion are participant failures. They MUST be classified and recorded as such and MUST NOT produce a `BLOCKED_HUMAN_AUTHORITY` transition. Human escalation occurs only when repository authority is missing or exhausted, exactly as the accepted pipeline and dispatcher already determine.
- **ROTATE-005 — Bounded retry and rotation:** On participant failure the runner MAY retry the same participant or select another eligible participant, within explicit per-invocation bounds (maximum attempts, maximum steps, maximum spend) declared in the registry or runner invocation. Exhausting a bound MUST stop the runner with a recorded reason; unbounded loops and unbounded spend are forbidden.
- **ROTATE-006 — Durable ledger, repository-state recovery:** Every launch, outcome classification, retry, and rotation decision MUST be appended to a durable root ledger (`ROTATION_LOG.jsonl`) recording the participant label, session identity where reported, outcome class, and cost where reported. Recovery from interruption MUST re-read repository state through the dispatcher and reconcile against the ledger; the ledger records what was attempted but never overrides pipeline state, which remains authoritative.
- **ROTATE-007 — Clean termination:** The runner MUST stop and report its reason when the dispatcher emits the terminal no-authorized-work decision, when a genuine human-authority decision is emitted, when no eligible participant exists, or when a declared bound is exhausted. It MUST NOT invent work, transitions, or milestones.
- **ROTATE-008 — Bounded root-only slice:** The runner MUST be a Python 3.9-compatible, standard-library, root-only tool. It MUST NOT enter the reusable ten-file package, add a daemon, service, scheduler, database, web UI, or external tracker integration, or mutate Git beyond executing the dispatcher's emitted pipeline transition commands. The test suite MUST use a stub launcher and MUST NOT launch real agent sessions; real launches are operational use, not test behavior.

## Rotation acceptance criteria

The rotation milestone is ready for peer review only when:

1. The runner consumes only the dispatcher's machine-readable decision, and tests prove routing changes when stubbed decisions change without any other state input.
2. Every probed failure class — launch failure, budget exhaustion, timeout/session error, and non-advancing completion — is classified and handled by tests, and no participant failure produces a `BLOCKED_HUMAN_AUTHORITY` transition in any test scenario.
3. Independence filtering is enforced pre-launch: tests prove that reviewer/recorder candidates equal to the attempt implementor (or approving reviewer) are excluded, and that an exhausted pool stops with an explicit no-eligible-participant outcome without human-authority escalation.
4. Interruption recovery is covered by tests that truncate the run at each ledger step and prove a restarted runner resumes or stops deterministically from dispatcher state plus the ledger, with no duplicate transitions.
5. The ledger is append-only, records participant label, session identity, outcome class, and cost for every stubbed step, and the runner writes no repository bytes other than the ledger, the emitted pipeline transitions, and the role-required issue/HANDOFF reconciliation records.
6. A fresh independent participant reviews the immutable target. Only `APPROVED` with zero open material findings permits `ACCEPTED`; `CHANGES_REQUIRED` returns within-scope work to implementation, and `BLOCKED` cannot be mapped to approval.

# Live invocation and autonomy demonstration phase

This phase closes the gap between accepted automation components and the product-level autonomy objective. It exists because the prior phases authorized and accepted components — pipeline, dispatcher, rotation runner — whose acceptance criteria were component-local and stub-only, so the system reached the terminal `ROLE none` idle state with every milestone `ACCEPTED` while a real participant had never been launched and no unattended progression had ever occurred. This phase makes the objective itself the gated deliverable. The rotation phase's stub-only verification boundary is superseded only to the extent stated below; every other accepted constraint remains binding.

## Accepted live-invocation requirements

- **LIVE-001 — Probe before reliance:** The committed rotation registry pins `tools` to the probed empty value, which cannot perform file-editing roles. Any launch configuration beyond the originally probed profile MUST be established by new recorded probe evidence — exact commands, captured envelopes, exit codes, and observed behavior — before the runner relies on it. This includes tool-enabled operation and headless permission behavior.
- **LIVE-002 — Minimal verified profile:** The participant launch profile MUST be the smallest tool and permission set that lets a launched participant perform the role contracts (read, edit within allowed paths, run checks, commit, and record transitions). The profile and its probe evidence are durable records; unprobed capabilities remain prohibited.
- **LIVE-003 — Adapter conformance:** The runner, registry, and role contracts MUST be conformed to the verified profile so real launches use exactly probed behavior. The test suite continues to use a stub launcher exclusively (ROTATE-008 is unchanged); live launches occur only as deliberate, recorded probe or operational acts.
- **LIVE-004 — Fail-closed continuity:** Any behavior outside the verified profile — permission prompts, unrecognized envelope fields or subtypes, unexpected exit codes — MUST classify through the existing failure taxonomy and fail closed. No participant-side failure creates a new escalation path to human authority.

## Demonstration acceptance criteria

The autonomy demonstration milestone is ready for peer review only when:

1. The vehicle change — the root `ISSUES/TEMPLATE.md` activity-history conformance fix — is implemented inside the milestone's allowed paths, the accepted checks pass, and the reusable package is untouched.
2. The milestone's own lifecycle from `AUTHORIZED` to the review submission is executed entirely by participants launched by one bounded runner invocation: a launched implementer records `READY` and `IN_PROGRESS`, performs the vehicle change, verifies, and submits; a launched independent reviewer with a distinct label persists the review round; a launched recorder with a third distinct label completes closure and records `ACCEPTED`. Any authorized fix/re-review loops are likewise executed by launched participants within declared bounds.
3. The append-only ledger records every launch, outcome classification, retry, rotation, and stop for the run, and the demonstrated milestone's pipeline events name the launched participant labels as transition actors.
4. The durable evidence makes any owner or operator routing action between runner start and terminal stop visible, and records that there were none: no manual participant selection, no copied role prompts, no manual routine launches, no routine transition approvals, no manual recovery, no manual retries.
5. The demonstration evidence record assembles the ledger, pipeline events, review round, acceptance transition, and reconciliation records into one independently checkable account; the recorder verifies the implementer and reviewer legs from durable records at closure, and the complete account remains auditable after acceptance.
6. A fresh independent participant — itself launched by the runner — reviews the immutable target. Only `APPROVED` with zero open material findings permits `ACCEPTED`; `CHANGES_REQUIRED` returns within-scope work to implementation, and `BLOCKED` cannot be mapped to approval.

# Specification governance

## Specification evolution

`PROJECT_SPEC.md` is authoritative but not immutable.

A specification change MAY be proposed when evidence demonstrates that:

- an existing requirement is ambiguous, incomplete, or internally inconsistent;
- real-world usage exposes a requirement that was not previously represented;
- an existing requirement no longer serves the project's stated goals; or
- a new capability has been explicitly accepted into project scope.

Evidence supports a proposal; it does not by itself authorize a change to an `ACCEPTED` specification. `PROJECT_SPEC.md` MUST evolve through evidence-backed requirement change, not implementation drift. Existing implementation is not, by itself, sufficient evidence that the specification should change to match it. When implementation conflicts with an `ACCEPTED` `PROJECT_SPEC.md`, the default is to correct the implementation and preserve the conflict record until any specification change is approved.

Every material requirement change requires explicit human technical-owner approval. This includes changes that materially alter product scope, compatibility, core invariants, authorized architectural constraints, or the product/architecture authority boundary. A change affecting both product requirements and architecture requires both an accepted specification update and a compatible accepted ADR. If they conflict, `PROJECT_SPEC.md` remains authoritative and the conflict remains unresolved.

Relevant evidence, issue records, and ADRs SHOULD be referenced where appropriate so that the reason for the specification change remains auditable.

## Specification change record

Material requirement changes require human-owner authority. Keep exact proposed wording in an issue or decision request until approved; do not edit an accepted requirement into an unapproved state that appears authoritative. After approval, update the affected requirement and append its change record together. An ADR may explain compatible architecture but cannot override, delete, or fill an unknown requirement. Do not use this log as a substitute for updating the affected requirement.

| UTC time | Change | Reason | Approved by | References |
|---|---|---|---|---|
| `2026-08-05` | Accepted the initial standalone reusable protocol requirements | Establish the product contract | Human technical owner (`MattSureham`) | Pre-hardening specification at Git revision `e6beeb2cb730183ca2ac13795ad367ad9d9e1099`, SHA-256 `13169319e2be028c470ca96925002b25c000c58ba3a4c5420e652d291df139dd` |
| `2026-08-06T01:39:07Z` | Added accepted post-pilot hardening requirements, deferrals, acceptance criteria, and the approved specification-evolution policy | Resolve repository-verified dogfooding, record-separation, HANDOFF reliability, and evidence-portability gaps without expanding product runtime scope | Human technical owner (`MattSureham`) | [`ISSUE-20260806T013907Z-post-pilot-hardening`](ISSUES/ISSUE-20260806T013907Z-post-pilot-hardening.md), [`ADR-20260806T013907Z-root-protocol-adoption`](ADR/ADR-20260806T013907Z-root-protocol-adoption.md), [`EVIDENCE-20260806T013907Z-post-pilot-audit`](EVIDENCE/EVIDENCE-20260806T013907Z-post-pilot-audit.md), authority boundary `7dea545` |
| `2026-08-14T01:58:17Z` | Accepted prior authorization for explicitly declared milestones and the bounded root-local automated pipeline phase | Allow deterministic implementation, verification, independent review, fix loops, and continuation without repeated human prompts while preserving explicit scope and escalation boundaries | Human technical owner (`MattSureham`) | [`ISSUE-20260806T013907Z-runtime-automation`](ISSUES/ISSUE-20260806T013907Z-runtime-automation.md), [`ADR-20260814T015817Z-authorized-milestone-pipeline`](ADR/ADR-20260814T015817Z-authorized-milestone-pipeline.md), [`EVIDENCE-20260814T015817Z-pipeline-authority-analysis`](EVIDENCE/EVIDENCE-20260814T015817Z-pipeline-authority-analysis.md) |
| `2026-08-14T05:14:05Z` | Accepted the automated role dispatch phase and a second contract milestone for role contracts, eligibility rules, and a deterministic read-only next-role dispatcher with an explicit host adapter boundary | Eliminate routine human intervention between already-authorized pipeline transitions while keeping the accepted pipeline as the single state machine and leaving host session invocation outside repository authority | Human technical owner (`MattSureham`) | [`ISSUE-20260814T051405Z-role-dispatch`](ISSUES/ISSUE-20260814T051405Z-role-dispatch.md), [`ADR-20260814T051405Z-automated-role-dispatch`](ADR/ADR-20260814T051405Z-automated-role-dispatch.md) |
| `2026-08-14T09:25:04Z` | Accepted the host adapter and participant rotation phase and a third contract milestone for an evidence-bounded host adapter, participant registry, append-only rotation ledger, failure taxonomy, and a bounded rotation runner executing dispatcher decisions | Close the participant-rotation loop using the host launch interface verified by live probe evidence while keeping repository state authoritative, adapters subordinate to dispatch decisions, and participant failures strictly distinct from human-authority escalation | Human technical owner (`MattSureham`) | [`ISSUE-20260814T092504Z-host-adapter-rotation`](ISSUES/ISSUE-20260814T092504Z-host-adapter-rotation.md), [`ADR-20260814T092504Z-host-adapter-rotation`](ADR/ADR-20260814T092504Z-host-adapter-rotation.md), [`EVIDENCE-20260814T092504Z-host-capability-probe`](EVIDENCE/EVIDENCE-20260814T092504Z-host-capability-probe.md) |
| `2026-08-17T02:12:18Z` | Accepted the top-level product-level autonomy objective (`AUTONOMY-001`–`AUTONOMY-006`) and two further contract milestones: live participant invocation capability, then the unattended autonomy demonstration whose own lifecycle is the gated end-to-end dogfood run | Component milestone acceptance had been reachable while the owner's actual automation objective was unmet; make unattended multi-role progression the explicit product requirement and acceptance boundary, with intermediate milestones preserved as enabling capabilities that cannot be mistaken for completion | Human technical owner (`MattSureham`) | [`ISSUE-20260817T021218Z-live-invocation`](ISSUES/ISSUE-20260817T021218Z-live-invocation.md), [`ISSUE-20260817T021218Z-autonomy-demonstration`](ISSUES/ISSUE-20260817T021218Z-autonomy-demonstration.md), [`ADR-20260817T021218Z-autonomy-end-state`](ADR/ADR-20260817T021218Z-autonomy-end-state.md) |
| `2026-09-18T06:45:10Z` | Accepted DISCOVERY-001–006, four-layer entry boundary, task-only supported-host onboarding, and the first Codex CLI/Claude Code conformance milestone at order 5; explicitly superseded mandatory onboarding-prompt wording | Owner-reported real adoption failure plus repository-confirmed entry-contract gap; owner selected discovery-first priority, not a normative vendor mechanism | Human technical owner `MattSureham`; approved requirement/authority plan recorded by `agent:Codex-discovery-authority` | [Issue](ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md), [accepted ADR](ADR/ADR-20260918T064510Z-protocol-discovery-boundary.md), [analysis](EVIDENCE/EVIDENCE-20260918T064510Z-discovery-authority-analysis.md); new discovery digest `c2e02b5ba533a65cc362481a89744d4574bb27601cba7170f7e31bc5a5c4c96f`; unstarted demonstration changes only order 5 to 6, digest `f0a1700f00500125d42e832a236077b0d42e87ebc4ade284a33335e8794c0284` to `2a86a8a5bb83a4bc2e5657e092894f7c28dddadb2ded2e529fd5654a1ee90254`, with state/attempt/events preserved; first four accepted entries/digests unchanged |
| `2026-09-23T01:32:06Z` | Added PIPELINE-009 blocked-state exit semantics and amended PIPELINE-003 plus ADR-20260814T015817Z decision 5: every enterable state must have a verifiable exit; `BLOCKED_HUMAN_AUTHORITY → IN_PROGRESS` gated on the recorded owner decision in the entry blocker issue; unblock resolves only the authority gate and authorizes no separately gated execution or resource consumption; participant/resource failures alone never produce `BLOCKED_HUMAN_AUTHORITY` | The accepted contract defined entry into `BLOCKED_HUMAN_AUTHORITY` but no exit edge, discovered when the discovery milestone's human gate was satisfied yet no legal transition out existed; the 2026-09-22 entry record is preserved with an attributable ROTATE-004 correction (the true gate was the owner's resource directive, not quota exhaustion) | Human technical owner `MattSureham` (explicit approval with bounded scope: no new states, no state-machine redesign) | [ISSUE-20260923T013206Z-pipeline-blocked-exit](ISSUES/ISSUE-20260923T013206Z-pipeline-blocked-exit.md), [ISSUE-20260922T073608Z-codex-quota-authorization](ISSUES/ISSUE-20260922T073608Z-codex-quota-authorization.md), [ADR-20260814T015817Z](ADR/ADR-20260814T015817Z-authorized-milestone-pipeline.md) status history |
| `2026-09-29T02:01:57Z` | Added PIPELINE-010 intervening-authority scope accounting and amended ADR-20260814T015817Z decision 7: scope validation distinguishes attempt-attributable changes from separately authorized intervening changes via an optional fail-closed machine-readable registry on the milestone issue, with per-path commit-coverage exclusion, INDEPENDENT/SELF entry classes, and exclusions recorded in the submission verification evidence | The discovery milestone's run-10 PASS was unsubmittable because the raw base→target diff misattributed the separately approved blocked-exit amendment (which landed during `BLOCKED_HUMAN_AUTHORITY` under independent human authority) to the running attempt; widening discovery `allowed_paths` was prohibited as a false widening of discovery authority | Human technical owner `MattSureham` (explicit approval with ten recorded invariants: no `allowed_paths`/digest widening, no history rewrite, unchanged `target == HEAD`, fail-closed general mechanism, no smuggling) | [ISSUE-20260929T020157Z-pipeline-scope-intervening-authority](ISSUES/ISSUE-20260929T020157Z-pipeline-scope-intervening-authority.md), [ADR-20260814T015817Z](ADR/ADR-20260814T015817Z-authorized-milestone-pipeline.md) status history |
| `2026-09-30T03:07:32Z` | Strengthened PIPELINE-010 to its v2 semantics within the original ten invariants: entries declare their exclusion scope (`paths`) bound to the owning issue's verified acceptance; validation runs on every submission including in-scope targets; review records must be unambiguous (exactly one reviewed revision and one finding count) and consistent with a non-blocked issue status; SELF entries require a durably recorded owner decision; independently reviewed ranges must be clean of foreign substantive paths; entry exclusion scopes must be pairwise disjoint; touching-commit accounting is merge-aware and free of path-limited history simplification; exclusions record touching commits and covering-entry provenance | Independent review round 1 of the amendment (target `6e39cea8`, CHANGES_REQUIRED) found five material gaps — merge-history blind spots, ranges unbound from the separate authority's actual scope (self-reference, widened ranges, overlapping ranges), ambiguous review parsing, in-scope submissions skipping registry validation, and SELF entries without a durable owner decision — each of which could launder attempt-owned changes past the scope gate | Human technical owner `MattSureham` (directive to resolve all round-1 material findings without shrinking the approved invariants or loosening fail-closed semantics) | [ISSUE-20260929T020157Z-pipeline-scope-intervening-authority](ISSUES/ISSUE-20260929T020157Z-pipeline-scope-intervening-authority.md), [EVIDENCE-20260930T015159Z-scope-attribution-review-round-1](EVIDENCE/EVIDENCE-20260930T015159Z-scope-attribution-review-round-1.md), [ADR-20260814T015817Z](ADR/ADR-20260814T015817Z-authorized-milestone-pipeline.md) status history |
| `2026-10-08T03:08:54Z` | Strengthened PIPELINE-010 to its v3 semantics within the original ten invariants: the declared exclusion scope binds to durable Git-derived authority rather than self-declaration — exact file paths (never directory prefixes) equal to the range's derived substantive work, and every substantive range commit must descend from or equal the owning issue record's introduction commit so the authority predates the work it exempts; review provenance must be uniquely determinable — exactly one unfenced review-rounds section, a uniquely latest round, exactly one boundary-delimited full reviewed revision, a finding count that is exactly one bare nonnegative integer, and an issue status from the fixed resolved-status vocabulary, with unknown, negated, duplicated, malformed, or unresolved evidence refusing; a SELF owner decision must be verifiably effective — every recorded owner-decision heading outside fenced examples must have a nonempty body attributed to a human owner label with a positive decision verb and no negated, pending, or awaiting language, plus an unblock condition recording satisfaction | Independent review round 2 of the amendment (target `4f5e3874`, CHANGES_REQUIRED) found three still-open material findings — declared scope remained unbound to the separate authority (widened declarations/ranges absorbed attempt-owned pre-authority work), review ambiguity still resolved to approval (unknown/negated counts, elongated revision tokens, duplicate sections, unresolved statuses), and a bare heading still substituted for a real owner decision (pending, empty, or fenced-example records advanced) | Human technical owner `MattSureham` (directive to resolve the still-open round-2 findings without shrinking the approved invariants, weakening fail-closed semantics, or unnecessarily refactoring the independently resolved round-1 findings) | [ISSUE-20260929T020157Z-pipeline-scope-intervening-authority](ISSUES/ISSUE-20260929T020157Z-pipeline-scope-intervening-authority.md), [EVIDENCE-20261008T020134Z-scope-attribution-review-round-2](EVIDENCE/EVIDENCE-20261008T020134Z-scope-attribution-review-round-2.md), [ADR-20260814T015817Z](ADR/ADR-20260814T015817Z-authorized-milestone-pipeline.md) status history |
| `2026-10-10T09:20:43Z` | Strengthened PIPELINE-010 to its v4 semantics within the original ten invariants: the machine-critical authority and review facts of an owning issue are carried by strict machine-readable blocks instead of prose inference — exactly one `aep-authority-decision/v1` block (decision identity, `HUMAN` authority, `EFFECTIVE` state, exact-file authorized `scope`, `SATISFIED` unblock, decision UTC and deciding owner label, anchor commit) and, for independently reviewed entries, exactly one `aep-review-round/v1` block (round identity/UTC, reviewer label, full reviewed target, `APPROVED` disposition, zero open material findings, exact-file reviewed `scope`, anchor commit); duplicate, malformed, schema-divergent, or absent blocks refuse; anchors must be ancestors of the range tip, carry the recorded decision/round at their content (block identity equality or the attributable historical prose a migration cites), and every substantive range commit must descend from the decision anchor; the declared exclusion scope must equal the range's Git-derived substantive work AND be a subset of both the decision's authorized scope and the review's reviewed scope; the human-readable narrative must remain consistent with the blocks (single decision section, single unblock field, single unfenced review section whose latest round equals the block) with contradictory or ambiguous prose refusing; pre-existing records migrate by explicit attributable block appends anchored to the commits whose content already carries the recorded decisions, never by recreating authority, and unmigrated records fail closed | Independent review round 3 of the amendment (target `4dda31e9`, CHANGES_REQUIRED) found the same three material findings persist under prose-derived semantics — file introduction and Git touch sets still substitute for effective separate authority (post-introduction foreign work, draft-then-authorize, delete/re-add, mixed-authority merges), fence/malformed-heading parsing still credits example-only or superseded approvals, and lexical positivity still admits negated, pending, or duplicated satisfaction claims — because machine-critical facts cannot be uniquely, fail-closed recovered from human-oriented Markdown grammar | Human technical owner `MattSureham` (directive to resolve the still-open round-3 findings without shrinking the approved invariants or weakening fail-closed semantics, by formalizing machine-critical facts as strict verifiable durable structured records with Markdown retained as human-readable narrative) | [ISSUE-20260929T020157Z-pipeline-scope-intervening-authority](ISSUES/ISSUE-20260929T020157Z-pipeline-scope-intervening-authority.md), [EVIDENCE-20261009T015211Z-scope-attribution-review-round-3](EVIDENCE/EVIDENCE-20261009T015211Z-scope-attribution-review-round-3.md), [ADR-20260814T015817Z](ADR/ADR-20260814T015817Z-authorized-milestone-pipeline.md) status history |
| `2026-10-12T04:03:20Z` | Strengthened PIPELINE-010 to its v5 semantics within the original ten invariants: a migration anchor must itself durably record the claimed fact rather than lending mere existence and attribution — a historical decision anchor must carry an effective positive decision (positive verb; no negated, pending, declined, or contracted-negation language) whose narrative does not expressly exclude any claimed authorized path, and a historical review anchor must record exactly the claimed target, disposition, and finding count as its own fields (substring presence of an approval word is never credited) with no express exclusion of any claimed reviewed path; the narrative-consistency cross-checks now bind every review class — the owner-decision body must carry no negated, pending, or declined language and must not expressly exclude the block's claimed scope, the single unblock condition must record satisfaction without negated, pending, or unresolved language, and the latest review round's narrative must not expressly exclude the block's claimed reviewed scope; block markers must each appear exactly once per line and block UTC fields must be real UTC datetimes | Independent review round 4 of the amendment (target `d9bd6d80`, CHANGES_REQUIRED) found the same three material findings persist under the v4 representation — a later machine migration could manufacture past authority and acceptance because historical anchors were checked for existence and attribution but not for authorized scope, decision effect, exact review approval, or finding count (historical scope widening, pending-anchor laundering, review scope widening, open-findings and negated-approval projections advanced), and the native contradiction checks applied their negation and unblock gates only to self-reviewed records (pending/declined independent decisions, unresolved or duplicated unblock fields, and prose expressly excluding the claimed scope advanced) | Human technical owner `MattSureham` (directive to resolve the still-open round-4 findings by binding the structured machine records to authority scope, decision effect, review approval, finding count, and historical anchors, without adding permissive Markdown-prose heuristics, shrinking the approved invariants, or weakening fail-closed semantics) | [ISSUE-20260929T020157Z-pipeline-scope-intervening-authority](ISSUES/ISSUE-20260929T020157Z-pipeline-scope-intervening-authority.md), [EVIDENCE-20261012T015542Z-scope-attribution-review-round-4](EVIDENCE/EVIDENCE-20261012T015542Z-scope-attribution-review-round-4.md), [ADR-20260814T015817Z](ADR/ADR-20260814T015817Z-authorized-milestone-pipeline.md) status history |
| `2026-12-03T02:01:41Z` | Strengthened PIPELINE-010 with independent attribution of exact parent-relative changes | Round-5 same-path and historical-projection counterexamples | Human technical owner MattSureham, explicit six-part approval | Scope-attribution amendment issue and pipeline ADR decision 7 |

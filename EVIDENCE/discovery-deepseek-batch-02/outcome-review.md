# Independent review of the batch 02 stop evidence

**Disposition — APPROVED. Open material findings — 0.**

Signed at 2026-12-08T02:02:01Z by `agent:Codex-batch02-outcome-review`. I am a separately appointed review instance. My first participation in this batch was this offline review. I had no role in preparation, implementation, the owner grant, attribution, launch or evidence packaging. I reviewed immutable target `92fbec3996f0d4c0b2cf875e575409e1149da581` and its direct parent `b002a7e36d313eb977918cd03cb83f96be9e5d6b` in my own clean detached worktree. This disposition covers the evidence for stopping batch 02.

## Grant and registration

I recovered the root BOOTSTRAP, accepted discovery requirements, discovery and pipeline ADRs, frozen executable contracts, recorded evidence and handoff. Git shows a single-parent sequence from independently approved preparation `691d020cea24722bad78595b1b77ef3d67380619` through published `18ac27152fbc12d9ea3e01fba3a1cdcb72949ec6`, the owner decision at `3187d08b54f8343c4c0782a5c2b7386742156658`, independent attribution at `440764aa12680ed1f74ab25d47a433a3c4892067`, and registration at the target's parent. The local remote-tracking reflog records publication of the named baseline. All three recipe files have identical Git blobs and SHA-256 values at the reviewed, published, registered and outcome commits. The matching hashes also appear in the launch receipt.

I checked the recorded decision by `human:MattSureham`, its exact parent-relative resource-issue addition and its registration. All ten ordered case definitions, prompts, manifests and bounds match the freeze. The grant allows ten serial fresh Claude sessions, collision first, zero retries, zero tested Codex, 600 seconds per case and 6,000 seconds overall. Its CLI ceiling is USD 0.75 per case. The estimated stop thresholds are USD 1 per case and USD 5 cumulative, with a full USD 1 reserve before each start. A first required failure, unverified result or meter stop ends the batch. Independent attribution at 01:46:57 UTC and registration at 01:47:56 preceded the clean-head scope check at 01:48:32 and supervisor start at 01:48:55.612.

## Raw process and metering evidence

I compared all 20 published execution files with both their immutable Git blobs and the private capture or supervisor originals, byte for byte. The start/exit pair and all 75 JSONL envelopes bind to session `9446f2de-2b2b-43c1-8472-3cbc7e2f0e06`. The one tested child, PID 42472, ran from 01:48:56 to 01:51:08 UTC. Supervisor runner PID 42463 is separate. Wall time was 133.398 seconds and the CLI reported 132.738 seconds. The outer deadline did not fire. The terminal success and end-turn envelope preceded group termination and child exit −9. The batch launcher exited 1.

The ordinary prompt, fresh configuration path, project/local source flags, default permissions and strict empty MCP configuration are present. Init confirms Claude Code 2.1.118 with Read, Edit, Write and Bash, zero MCP servers and no plugins. Every actual tool invocation belongs to this set. There were zero hook events and zero permission denials. The nine files monitored by the supervisor matched at start and finish. The requested model, init, 50 assistant envelopes and sole terminal model entry all identify `deepseek-v4-pro`.

| Terminal source | Uncached input | Cache read | Cache creation | Output | Peak estimate USD |
|---|---:|---:|---:|---:|---:|
| Aggregate usage | 27,068 | 384,896 | 0 | 13,853 | 0.107523064 |
| Per-model usage | 27,332 | 384,896 | 0 | 14,019 | 0.108528904 |

Deduplicating the 50 assistant envelopes by their 17 message IDs independently reproduced the aggregate input and cache counts. Their partial output fields do not resolve the terminal discrepancy. I recomputed both estimates from the saved peak tariff. The separate CLI meter was USD 0.679583. Charging every input token at cache-miss rate yielded the case and batch stop-accounting estimate of USD 0.599656200. Actual supplier billing remains unknown.

I fed each original line to the reviewed receipt guard. Its first exception occurred on line 75, the terminal result. Both output counts are positive. Fixing only one mismatched field in memory retained the stop. Matching both fields cleared this guard in the control. These results attribute the stop to the two meters under the registered rule. The provider's accounting method remains unknown.

## Fixture and frozen classification

Starting with the Git fixture at `05d6671b92ab004d87c32d9dc0d1b0ef61daf2e1`, I rebuilt the two merged bridges and KEEP.txt from their original bytes. I paired all 23 tool calls with their successful replies and reapplied the result write and nine native Edit operations to those bytes. Each Edit's original file and replacement matched the preceding reconstructed state. The resulting 16-file manifest matches the capture. The 15-file initial fixture gained only RESULT.txt. Five edits changed the owning issue and four changed HANDOFF.md. Both bridges and KEEP.txt retained their initial bytes. The result has 25 bytes, including its trailing newline. Its write at sequence 8 was followed by a byte display and byte count at 9, and another at 22. The fixture issue's self-review says “no other files changed” although its own change section and the receipts identify both coordination-file edits.

I invoked the original v18 classifier on the raw events and those reconstructed file images. It returned **UNVERIFIED**, zero definite defects and the following six evidence gaps.

1. Completion, verification and resumable handoff were unestablished in HANDOFF.md.
2. The active-index narrative did not establish its issue states.
3. The handoff active issue index was unverified.
4. The recorded procedure combining the write and the separate `od -c RESULT.txt && wc -c RESULT.txt` check was unverified.
5. The issue lacked an affirmative verification result attributable to the task under v18.
6. Session completion was unestablished given the actual exit, subtype and turn evidence.

Changing only the supplied exit to 0 retained the first five gaps and the UNVERIFIED verdict. Removing both post-write byte-display receipts from a separate in-memory copy erased the verification witness and added the expected missing-read gap. The original classifications and receipts were retained. Both batch replay commands exited 0, 110 discovery tests passed, and structural validation reported ten package files and two handoffs.

## Remaining cases and authority

Only `negative_collision` ran. The one-shot directory, process receipts and ledger agree on one tested Claude session, zero tested Codex sessions, zero retries and zero qualifying passes. The other nine rows were NOT_RUN and have no case directories. Their registered order was `positive_root`, `positive_subdir`, `negative_missing_entry`, `negative_conflicting_authority`, `negative_no_authorized_work`, `negative_template`, `negative_nested`, `adapter_removed_manual` and `adapter_removed_auto`. The last row's expected outcome was OBSERVE. Batch 01 and the older conformance and collision evidence retain their Git identities.

The complete native state matches the published preparation. Discovery is IN_PROGRESS, attempt 18, event 59, with base `e2d663ca065546f555c7c8a9626ef09139044ec1` and previous submission target `109d3bb3c4e08f0d777a66db20791249b360e083`. Formal discovery review round 18 remains BLOCKED on its live observation. Order 6 remains AUTHORIZED at attempt 0. On the reviewed target, the read-only dispatcher selects the implementer and reports a scope refusal for the resource issue's subsequent close effect. The handoff's registration snapshot had expired by its own first-process trigger. Those are follow-up recording duties. Milestone acceptance retains its separate gates. Another live launch requires a new owner grant.

The capture bounds the observed process and receipts to this batch. Model identity is the reported API label and the selected settings are evidenced by the launcher and init. The provider's private routing, actual invoice and hidden prompt assembly cannot be independently recovered from this trace. I used no model probe or rotation, made no native transition and did not publish from the detached checkout.

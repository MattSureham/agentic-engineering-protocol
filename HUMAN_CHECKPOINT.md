# Human checkpoint

Updated 2026-12-08T02:02:23Z by agent:Codex-deepseek-batch-01. Discovery attempt 18 is IN_PROGRESS at event 59 on its original base. The [last formal milestone review](EVIDENCE/EVIDENCE-20261203T120436Z-discovery-review-round-18.md) remains BLOCKED on a qualifying Claude collision observation. Order 6 is AUTHORIZED at attempt 0.

## Owner decisions

The [batch 02 grant](ISSUES/ISSUE-20261208T014400Z-isolated-deepseek-batch-02-authorization.md) is consumed and CLOSED. One tested Claude Code 2.1.118 process reported deepseek-v4-pro with empty MCP. The two terminal usage meters differed by 264 uncached input and 166 output tokens. The batch stopped after 133.398 seconds, with zero retries and zero tested Codex processes. The result file and post-write read were correct. Frozen v18 classified collision UNVERIFIED, with five issue/handoff evidence gaps and a session-completion gap after the collector terminated the child. The nine remaining cases are NOT_RUN. [All cases, actual receipts and costs](EVIDENCE/discovery-deepseek-batch-02/outcome.md)

The CLI reported USD 0.679583. The per-model peak-tariff estimate was USD 0.108528904, and the conservative all-miss estimate used for stop accounting was USD 0.599656200. Invoiced cost is unknown. The [independent outcome review](EVIDENCE/discovery-deepseek-batch-02/outcome-review.md) approved the stop evidence with zero material findings. [Independent attribution](EVIDENCE/ISSUE-20261208T014400Z-isolated-deepseek-batch-02-authorization-attribution.json) covers grant creation and closure, zero outstanding. All prior machine events and the earlier batch 01 stop are preserved. [Native scope](EVIDENCE/discovery-deepseek-batch-02/terminal-scope.json) · [Batch 01](EVIDENCE/discovery-deepseek-batch-01/README.md#terminal-outcome)

The next work is offline analysis of the two terminal meters and the five record-evidence gaps using the retained bytes. Live execution is stopped. A future run needs a separate owner decision. Memoryd and long-term-mem remain outside this milestone.

## History

The full previous checkpoint, including all authored updates, is preserved by `git show 7a894a102e39bcf488936ab7bbedbbbc60cbaac3:HUMAN_CHECKPOINT.md`. Original SHA-256 d72dd8c1e77c5a1ca82d1da1a169358b51c099640eb7d3ca96bfc1d154cbeeee. Current findings and verification belong to the linked issues.

Previous checkpoint snapshot: `10f9dccd63bd99712d19a47774b451af910fcd73:HUMAN_CHECKPOINT.md`.

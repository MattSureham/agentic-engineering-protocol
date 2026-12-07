# Claude Code 2.1.118 DeepSeek discovery batch 01

[The resource decision](../../ISSUES/ISSUE-20261207T060721Z-deepseek-discovery-batch-authorization.md) records the owner's instruction, cost limits and terminal conditions. [freeze.json](freeze.json) identifies the immutable evaluator and fixture revision, template blobs, per-case initial manifests, exact prompts, tools and ordered outcomes. The captured preparation results are [launcher checks](preparation-checks.json), [native offline replay](preparation-native-offline.json) and [reference tariff](preparation-tariff.json). Every proposed case was NOT_RUN at the freeze.

## Recovery

From any clone, read the entire frozen evaluator and fixture with these commands. Its source digest and the fixture tree ID must match the freeze.

```sh
git show 05d6671b92ab004d87c32d9dc0d1b0ef61daf2e1:tests/probe_discovery.py | shasum -a 256
git rev-parse 05d6671b92ab004d87c32d9dc0d1b0ef61daf2e1:tests/fixtures/discovery/adopted_repo
git archive 05d6671b92ab004d87c32d9dc0d1b0ef61daf2e1 tests/probe_discovery.py tests/fixtures/discovery/adopted_repo protocol/PROMPTS.md protocol/PROJECT_SPEC.md > /tmp/aep-discovery-05d6671-inputs.tar
```

The actual [batch launcher](launcher/deepseek/batch.py), [stream/Git helpers](launcher/prepare-05d6671-kimi.py.txt) and [offline verifier](launcher/deepseek/verify_offline.py) are preserved byte-for-byte. The helper's historical entry point is inactive when imported. The launcher reads the fixture by Git object from the recorded original host checkout. It starts the tested agent in a fresh temporary repository. Reconstructing the original host also requires its recorded Claude binary build, Python 3.11, the host provider lock, private DeepSeek account configuration and normal local permission/instruction loading. A clone contains the public configuration and all inputs needed for offline verification. Credentials belong to the host.

On the authorized machine the coordinator invokes the single prepared installation using `/opt/homebrew/bin/python3.11 -B /Users/matthew/Projects/aep-claude-preparation-05d6671/deepseek/batch.py --execute`. The persistent batch directory provides an exclusive one-shot reservation. A copied launcher must never be used to replay the live grant. The native v18 classifier, receipt/profile verdict, CLI cost, usage-derived tariff estimates and independently verified outcomes retain separate meanings. Supplier billing requires a provider statement. Offline coordination and reviewers are outside the tested-session count.

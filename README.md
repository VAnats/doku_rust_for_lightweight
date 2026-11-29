# DOKU AI Knowledge Base for Rust

An AI-first technical knowledge base for building DOKU integrations in Rust. **Not a runnable SDK, payment service or DOKU-official library.**

## Use it

Do not read the whole repository. Create a task-scoped context pack:

~~~bash
python tools/build_context.py --list
python tools/build_context.py --task snap.qris.generate --for-code --output .ai-context.md
~~~

Use \`--deep\` only when lifecycle/workflow context is needed. Attach \`.ai-context.md\` to your coding assistant and describe the change you need.

## Start points

- [DOKU_AI.md](DOKU_AI.md) — minimal AI rules and retrieval strategy.
- [Context routes](catalog/context-routing.json) — supported task IDs.
- [Quick references](docs/ai/quickrefs/README.md) — compact product-specific context for common tasks.
- [Source inconsistencies](docs/ai/source-inconsistencies.md) — official documentation conflicts that block safe implementation.
- [Operation records](catalog/operations.json) — canonical operation inventory and evidence.
- [Protocol records](catalog/protocols.json) — Non-SNAP/SNAP/MCP signing rules.
- [Coverage](docs/coverage.md) — extracted vs discovery-only scope.
- [Extraction standard](docs/ai/operation-extraction-standard.md) — definition of a complete operation contract.
- [Interoperability plan](docs/ai/interoperability-test-plan.md) — local fixtures vs official examples vs Sandbox evidence.
- [Source synchronization](docs/ai/source-sync.md) — weekly official index snapshots.
- [Source conflicts](docs/ai/source-inconsistencies.md) — unresolved official documentation discrepancies.

## Knowledge layers

| Layer | Contents |
|---|---|
| Canonical data | \`catalog/operations.json\`, \`catalog/protocols.json\` |
| Retrieval | \`catalog/context-routing.json\`, \`tools/build_context.py\` |
| Product knowledge | \`docs/products/\` |
| Workflows | \`docs/workflows/\` |
| Rust references | \`reference/rust/\` |
| Source of truth | Official DOKU developer and product documentation |

## Current source indexes

- Developer API: https://developers.doku.com/llms.txt
- DOKU product documentation: https://docs.doku.com/llms.txt
- Developer docs MCP: https://developers.doku.com/~gitbook/mcp
- DOKU Docs MCP: https://docs.doku.com/~gitbook/mcp

## Keep official sources synchronized

Run `python tools/sync_sources.py` to compare the official DOKU indexes. The weekly GitHub workflow opens a review PR when an index changes; it never auto-edits endpoint contracts.

## Validate changes

~~~bash
python tools/audit_kb.py
python -m unittest discover -s tests -p "test_*.py" -v
~~~

DOKU is authoritative for current endpoint contracts and merchant entitlements. Each operation record carries its source and evidence status. A public source link is not proof that an operation is enabled for a merchant.

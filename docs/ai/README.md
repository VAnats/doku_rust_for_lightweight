# AI assistant handbook: DOKU integrations in Rust

## What this repository is

This is a curated, AI-oriented knowledge base for coding assistants that build DOKU integrations in Rust. It is designed for tools such as GitHub Copilot, Claude Code, Cursor and ChatGPT coding workflows.

It is NOT a runnable payment gateway, deployable backend, official DOKU SDK or guarantee that every DOKU API has a complete typed Rust implementation.

Its value is the product map, protocol map, endpoint discovery catalogue, lifecycle guidance, Rust implementation playbook, official source links and agent rules.

## Read order

1. Root AGENTS.md - rules for all agents.
2. docs/ai/decision-tree.md - determine which product fits the task.
3. docs/ai/protocol-selection.md - determine authentication and signature.
4. docs/ai/endpoint-catalog.md - discover operations and official pages.
5. docs/official-reference-index.md - broad official documentation index.
6. docs/ai/rust-implementation-playbook.md - translate an API contract into Rust.
7. docs/ai/payment-lifecycle.md - create, instruct, notify, status and fulfilment.
8. docs/ai/webhook-playbook.md - reliable notification processing.
9. docs/ai/production-safety.md - production invariants.
10. docs/ai/field-glossary.md - DOKU field semantics and Rust type cautions.
11. docs/ai/current-product-changes.md - current product/version watchlist.
12. docs/coverage.md - evidence and completeness ledger.

## How an AI should answer a DOKU request

Determine merchant country/region, product family, exact payment channel, protocol, environment, credentials/entitlements, requested operation, and notification/reconciliation behavior.

Then read the official source page for the exact operation. Extract the endpoint contract before coding. If the source page is inaccessible, say so and request the source material; never fill gaps by guessing.

## Evidence labels

- DISCOVERED: page exists in an upstream index.
- DOCUMENTED: page contents were read and its behavior summarized.
- SPEC_EXTRACTED: method/path/headers/schema/lifecycle transcribed.
- RUST_EXAMPLE: example derived from the confirmed contract, not necessarily executed.
- TESTED_SANDBOX: tested using Sandbox merchant credentials, with no secrets stored here.
- VERIFIED: interoperability confirmed against documented contract and tests.
- MERCHANT-SPECIFIC: needs activation, channel ID, key registration, approval or merchant settings.
- UNKNOWN: not established by the available evidence.
- ARCHIVED: only an old/legacy source is available.

A link in an index is DISCOVERED, not SPEC_EXTRACTED. A code example is not TESTED_SANDBOX.

## Structure

- docs/ai/: agent instructions, workflow, protocol and Rust playbook.
- docs/products/: per-product engineering guides.
- docs/workflows/: end-to-end flows.
- catalog/: machine-readable endpoint/product metadata.
- docs/sources/: source manifest and update process.
- reference/rust/: reusable Rust examples and implementation patterns.
- docs/official-reference-index.md: discoverable official URLs.
- docs/coverage.md: evidence and completeness ledger.

## Source distinction

developers.doku.com is the developer API reference. docs.doku.com is broader product, dashboard, operations, limits, onboarding and update documentation. A product in docs.doku.com may be a dashboard/no-integration workflow, not a callable HTTP API.

Both official sites publish llms.txt indexes and GitBook MCP endpoints. Consult upstream sources whenever the local index or extracted spec may be stale.

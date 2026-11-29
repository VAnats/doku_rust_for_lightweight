# DOKU Rust - AI Integration Knowledge Base

An AI-first reference repository for developers who want to build DOKU payment integrations in Rust.

**This is not a runnable SDK, Cargo library, payment server or DOKU-official project.** It is a documentation and code-reference corpus intended to give AI coding assistants the context needed to discover DOKU APIs, select the correct protocol, understand endpoint workflows and generate accurate Rust implementations inside a user's actual application.

## Start here

1. [AI context entry point](DOKU_CONTEXT.md)
2. [Agent rules](AGENTS.md)
3. [AI assistant handbook](docs/ai/README.md)
4. [Product decision tree](docs/ai/decision-tree.md)
5. [Protocol selection](docs/ai/protocol-selection.md)
6. [Endpoint catalogue](docs/ai/endpoint-catalog.md)
7. [Official documentation index](docs/official-reference-index.md)
8. [DOKU field glossary](docs/ai/field-glossary.md)
9. [Current product changes](docs/ai/current-product-changes.md)
8. [Rust implementation playbook](docs/ai/rust-implementation-playbook.md)

## What the repository contains

| Area | Purpose |
|---|---|
| AGENTS.md / CLAUDE.md / Copilot / Cursor rules | Teach coding agents how to use this knowledge base safely |
| docs/ai/ | Product selection, protocol rules, lifecycle, webhooks, Rust playbook and production safety |
| docs/products/ | Product-by-product guides |
| docs/workflows/ | End-to-end integration flows |
| catalog/endpoints.yml | Machine-readable operation inventory with method/path/evidence/source where known |
| catalog/official-pages.yml | Machine-readable official source manifest |
| docs/sources/ | Source discovery and update policy |
| reference/rust/ | Rust signing and webhook patterns for AI reuse |
| docs/official-reference-index.md | Curated official DOKU developer and product documentation links |
| docs/coverage.md | Evidence and extraction status; shows what is known and what remains to extract |

## DOKU product coverage map

- DOKU Checkout.
- Direct API: SNAP and Non-SNAP.
- Virtual Account: BJB, Sinarmas, BCA, BRI, Mandiri, BNI, Permata, Danamon, CIMB, BSI, BNC, BTN and BSS.
- QRIS: generate, query, refund, decode, payment and cancel.
- E-Wallet: DANA, i.saku, OVO and ShopeePay.
- Direct Debit: Allo Bank, BRI, CIMB and Mandiri.
- Cards, OVO Push Payment, LinkAja, Paylater, Jenius Pay, Alfa Group and Indomaret.
- Refund Service, Kirim DOKU, payout, finance and settlement.
- Account Billing, DOKU Biller, Subscription and Billing, FlexiBill and PayChat.
- Embedded Wallet, Sub Account V1/V2 and Partner API.
- DOKU MCP Server and AI Agent Toolkit.
- Dashboard/no-integration products such as Payment Link, Digital Catalog, Customer Static VA, dashboard QRIS and Virtual Terminal.

Coverage does not mean every operation has a fully extracted schema. Read [coverage.md](docs/coverage.md) and [endpoint-catalog.md](docs/ai/endpoint-catalog.md).

## Official sources

- DOKU Developer API: https://developers.doku.com/
- Developer API index: https://developers.doku.com/llms.txt
- Developer API MCP: https://developers.doku.com/~gitbook/mcp
- DOKU Docs: https://docs.doku.com/
- DOKU Docs index: https://docs.doku.com/llms.txt
- DOKU Docs MCP: https://docs.doku.com/~gitbook/mcp

The upstream llms.txt files are the continuously updated discovery indexes. The local index is curated and may lag new product updates.

## Critical rules

- Never guess endpoint paths, channel IDs, service codes, request fields, auth requirements or merchant permissions.
- Distinguish Non-SNAP, SNAP B2B token RSA, SNAP symmetric transaction HMAC-SHA512, SNAP asymmetric transaction RSA, legacy APIs and MCP authentication.
- Read the exact operation page before generating Rust.
- Sign exactly the bytes sent and preserve exact request target.
- Treat payment timeouts as ambiguous and reconcile before retry.
- Verify notifications against raw request bytes and make them idempotent.
- A redirect is not proof of payment.
- Mark facts as DISCOVERED, DOCUMENTED, SPEC_EXTRACTED, RUST_EXAMPLE, TESTED_SANDBOX or VERIFIED honestly.

## Copyright and attribution

This repository summarizes and organizes DOKU's published technical documentation and links to official pages. It does not intend to mirror the entire DOKU documentation verbatim. DOKU is the authority for API contracts and product entitlements.

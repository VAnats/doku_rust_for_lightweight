# DOKU_AI.md — Minimal AI entrypoint

This repository is a DOKU integration knowledge base for coding assistants building DOKU integrations in Rust. It is NOT a runnable SDK, Cargo crate, payment service or official DOKU product.

## Retrieval: minimize context
Do NOT read the whole repository. Resolve the request to one task ID in `catalog/context-routing.json`, then build the smallest context pack:

```bash
python tools/build_context.py --list
python tools/build_context.py --task snap.qris.generate --for-code --output .ai-context.md
```

Read only the matching operation/protocol records and routed documents. Use `--deep` only when end-to-end analysis is requested. Add a route when a task is missing; do not dump all docs. Generated `.ai-context.md` is disposable and ignored by Git. For unknown or incomplete operations, follow `docs/ai/operation-extraction-standard.md` before expanding the catalogue.

## Authority order
1. Exact current DOKU page for the operation.
2. Matching record in `catalog/operations.json`.
3. Matching protocol in `catalog/protocols.json` and product guide.
4. Rust/webhook/production playbook.
5. README and overview documents (navigation only).

Official indexes: https://developers.doku.com/llms.txt and https://docs.doku.com/llms.txt. Both official sites expose GitBook MCP at `/~gitbook/mcp`. Review `docs/ai/source-sync.md` and the source-sync report when an index snapshot changes.

## Hard rules
- Never invent path, method, header, field, enum, response code, channel ID, entitlement, credential or retry behavior.
- Select protocol per operation: Non-SNAP HMAC-SHA256; SNAP B2B token RSA; SNAP symmetric HMAC-SHA512; SNAP asymmetric RSA; legacy/product-specific; or MCP auth. They are not interchangeable.
- If an official source conflicts with itself, mark NEEDS_CONFIRMATION. Do not generate a production request from an arbitrary choice.
- Mark evidence honestly: DISCOVERED, DOCUMENTED, SPEC_EXTRACTED, NEEDS_CONFIRMATION, RUST_EXAMPLE, TESTED_SANDBOX, VERIFIED. Also inspect each operation's schema_coverage: discovery_only, partial, partial_blocked or full. SPEC_EXTRACTED does not mean the complete OpenAPI schema is transcribed.
- Rust: serialize once, sign the exact bytes sent, preserve request path/query, follow endpoint timestamp, verify responses where required, and never log secrets.
- Payment/refund/payout timeout is ambiguous: reconcile before retry. Webhooks verify the source-defined bytes/signature and are idempotent. Follow `docs/workflows/notification-lifecycle.md` and `docs/workflows/check-status.md`; notification retries are not API request retries. Redirect is not payment proof.
- Confirm merchant activation, region, credential scope and environment. Public docs do not grant entitlement.
- Before marking an operation full, satisfy `docs/ai/operation-extraction-standard.md`. Distinguish synthetic local vectors from official-example and merchant-Sandbox evidence; see `docs/ai/interoperability-test-plan.md`.
- Cite exact official URLs. State unknowns. Never claim all DOKU APIs are extracted or tested.

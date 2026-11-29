# Instructions for AI coding agents

## Mission

This repository is an AI-first DOKU integration knowledge base for building payment integrations in Rust. It is NOT a running SDK, payment service, or deployable application. Its purpose is to teach coding assistants how DOKU products work, where documented APIs are described, which protocol applies, and how to implement correct Rust integrations in a user's actual application.

Read these files before answering or changing code:
1. docs/ai/README.md
2. docs/ai/decision-tree.md
3. docs/ai/protocol-selection.md
4. docs/ai/endpoint-catalog.md
5. docs/ai/field-glossary.md
6. docs/ai/current-product-changes.md
7. docs/coverage.md
8. docs/official-reference-index.md

## Source rules

- Official DOKU documentation is authoritative: https://developers.doku.com/ and https://docs.doku.com/.
- Current machine-readable indexes: https://developers.doku.com/llms.txt and https://docs.doku.com/llms.txt.
- Agent-accessible documentation: https://developers.doku.com/~gitbook/mcp and https://docs.doku.com/~gitbook/mcp.
- Before generating an endpoint implementation, read the exact official page for that endpoint.
- Never infer an endpoint path from a product name or a neighboring provider.
- Distinguish current pages from archived pages. Archived references are for maintaining existing integrations unless DOKU confirms that they remain applicable.
- Merchant activation, channel IDs, service codes, credentials, limits and entitlements must never be invented.
- If a fact cannot be confirmed, mark it UNKNOWN / NEEDS OFFICIAL CONFIRMATION.
- Cite the official source URL in technical answers and record the source-check date for changing behavior.
- Do not reproduce the entire official documentation verbatim. Summarize, model and link to it.

## Protocol selection is mandatory

Identify the protocol from the exact API page:
- DOKU Checkout / Non-SNAP: Non-SNAP request signature.
- SNAP B2B token: asymmetric RSA signature over client ID and timestamp.
- SNAP symmetric transaction: HMAC-SHA512; canonical string includes the access token.
- SNAP asymmetric transaction: RSA signature; canonical string differs and does not include the access token.
- Legacy provider-specific APIs: follow their exact legacy contract.
- DOKU MCP Server: separate MCP API-key/authentication contract.
- Refund Service, Payout, Partner, FlexiBill, Wallet and PayChat may have dedicated protocols and credentials.

Never assume that every SNAP transaction uses RSA just because SNAP token acquisition uses RSA. Token and transaction signature modes are distinct.

## Rust implementation rules

When asked for code:
- Produce code for the user's actual application architecture, not an imagined SDK interface.
- Prefer idiomatic Rust, explicit types, serde/serde_json, reqwest with rustls, and a small reusable signing layer.
- Serialize the request body once. Sign the exact bytes that are sent.
- Preserve the exact endpoint path and query string used by the HTTP request.
- Keep Non-SNAP, SNAP symmetric, SNAP asymmetric and product-specific auth separated.
- Use UTC or merchant-local offsets exactly as the endpoint specification says. Never hard-code WIB globally.
- Never log secrets, authorization headers, access tokens, private keys, PAN/CVV or sensitive customer data.
- Use secret storage/environment variables; never put real credentials in examples.
- Use exact DOKU response models only when sourced. Use serde_json::Value temporarily for changing schemas and label it untyped.
- Validate HTTP status, DOKU response code, response signature where required, and application status separately.
- Treat timeouts as ambiguous outcomes. Reconcile before retrying non-idempotent payment/refund/payout requests.
- Make webhooks idempotent and replay-resistant. Verify against raw request bytes before business processing.
- Never mark an order paid from a browser redirect alone.
- Treat amount, currency, merchant reference, channel, expiry and state transitions as critical invariants.

## Endpoint implementation checklist

For every operation, capture:
1. Product, provider/bank and protocol.
2. HTTP method and exact path.
3. Sandbox and Production hosts.
4. Required/optional headers and value rules.
5. Credential types and token prerequisites.
6. Request schema, field types, requiredness, formats, limits, enums and constraints.
7. Exact signature canonicalization, digest, encoding and timestamp requirements.
8. Response schema, customer instruction and identifiers.
9. HTTP errors, DOKU response codes and retryability.
10. Notification/inquiry schema and signature verification.
11. Check-status, cancellation, refund and expiry behavior.
12. Sandbox scenarios, test fixtures and known limitations.
13. Official source URL and date checked.

A generic HTTP transport is NOT an endpoint implementation. Use evidence statuses: DISCOVERED, DOCUMENTED, SPEC_EXTRACTED, RUST_EXAMPLE, TESTED_SANDBOX, VERIFIED, UNKNOWN, ARCHIVED.

## Repository maintenance

- Update docs/coverage.md and docs/official-reference-index.md when source coverage changes.
- Keep docs/ai/current-product-changes.md synchronized with the DOKU Docs change index.
- Update catalog/endpoints.yml for every discovered operation.
- Add per-product guides under docs/products/ and workflows under docs/workflows/.
- Keep docs/sources/manifest.yml and docs/sources/source-audit.md current.
- Add evidence notes for non-obvious facts.
- Do not introduce a Cargo workspace or claim that this repository builds as a library. It is intentionally a reference corpus.
- Keep examples self-contained and mark placeholders. Examples are not a substitute for source-specific endpoint schemas.

## Response discipline

When answering from this repository, state the product and protocol, identify the exact source page, separate confirmed facts from unknowns, and explain where request signing, response parsing and webhook processing fit into the user's application. Never claim complete coverage just because an endpoint appears in an index.

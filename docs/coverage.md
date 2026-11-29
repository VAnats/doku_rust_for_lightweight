# Knowledge-base coverage

Last structured catalogue review: 2026-11-29.

This repository is a documentation and reference corpus, not an SDK. Coverage is tracked per operation and per source, not by the number of Markdown pages.

## Canonical catalogue

- \`catalog/operations.json\`: 90 operation/provider records.
- \`catalog/protocols.json\`: 5 shared auth/signature protocol records.
- \`catalog/context-routing.json\`: 46 task-specific retrieval routes.
- \`tools/build_context.py\`: context-pack generator.
- \`tools/audit_kb.py\`: local integrity and route validation.

Current operation status distribution is calculated from the JSON catalogue. Current status distribution: 29 SPEC_EXTRACTED, 6 NEEDS_CONFIRMATION and 55 DISCOVERED. All extracted records currently remain partial; no operation is marked as a complete end-to-end specification. Use the catalogue itself for exact counts rather than copying totals into prompts.

## Extracted contracts

- Non-SNAP request and response signature canonicalization.
- SNAP B2B RSA access-token signature; timestamp serialization marked NEEDS_CONFIRMATION because source prose/sample conflict.
- SNAP symmetric HMAC-SHA512 and SNAP asymmetric RSA transaction signatures.
- DOKU Checkout create payment and Cancel Order (unpaid VA/QRIS, merchant opt-in).
- Non-SNAP Card Refund/Void with original Authorize/Capture Request-Id, refund modes and cumulative refund constraints.
- SNAP QRIS Generate, Query, Refund, Decode, Payment and Cancel/Expire. Payment body is NEEDS_CONFIRMATION due to a published OpenAPI mismatch.
- SNAP VA Create path/service code shared by seven inspected bank guides.
- Non-SNAP Check Status GET by invoice number/Request-Id.
- Non-SNAP Card Refund/Void with original Authorize/Capture Request-Id, refund type and cumulative refund constraints.
- SNAP Check Status for Virtual Account and shared Direct Debit/E-Wallet paths; response schemas remain partial due to provider/status variants.
- Kirim DOKU Check Status method/path/response extracted, request blocked due to an OpenAPI required-list/property mismatch.
- Kirim DOKU Unpaid Notification and Refund Notification callbacks: partial body/acknowledgement schema, idempotent response codes; signature algorithm/direction still needs DOKU confirmation.
- BCA VA Direct Inquiry, Delete and Update operations.
- DANA one-time payment; OVO binding/balance/payment/refund/unbinding; Allo Bank binding/balance/payment/refund/unbinding. Allo unbinding path is NEEDS_CONFIRMATION.
- Alfa O2O DGPC, MGPC, DIPC and PATCH update/cancel. DGPC/MGPC reusable_status wire type is NEEDS_CONFIRMATION.

## Discovery-only coverage

The operation catalogue also indexes provider/product sources for:
- SNAP B2B2C token, other VA banks, i.saku, ShopeePay and BRI/CIMB/Mandiri Direct Debit.
- Non-SNAP Card, OVO Push Payment, LinkAja, Akulaku, Kredivo, Indodana and Jenius Pay.
- Indomaret O2O.
- Kirim DOKU, Refund Service, Partner API, FlexiBill, PayChat, settlement, wallet and sub-account services.
- MCP Server.

For these records, \`method\` and \`path\` intentionally remain null until extracted from the exact source. Do not generate requests from discovery-only records.

## Schema completeness

Evidence status and schema completeness are separate dimensions. `SPEC_EXTRACTED` means known endpoint facts have been transcribed; it does not imply every request/response property, code, callback and edge case is present. Each operation includes `schema_coverage`: `discovery_only`, `partial`, `partial_blocked` or `full`. No operation should be treated as fully complete unless its record explicitly says `full` and is supported by complete current source evidence.

## Evidence meanings

| Status | Meaning |
|---|---|
| DISCOVERED | Source exists in DOKU's official index; contract not yet extracted |
| DOCUMENTED | Product behavior summarized; fields/path may be incomplete |
| SPEC_EXTRACTED | Method/path/protocol and listed fields transcribed from official source |
| NEEDS_CONFIRMATION | Official source has conflicting or incomplete contract details |
| RUST_EXAMPLE | An illustrative Rust reference exists; not necessarily DOKU-tested |
| TESTED_SANDBOX | Interoperability tested with Sandbox merchant credentials |
| VERIFIED | Contract independently verified with tests and source evidence |

## Not claimed

- Every DOKU API field or error code has been extracted.
- Discovery-only providers are ready for implementation.
- Rust snippets are a compiled/complete library.
- Any DOKU payment/refund/payout transaction has been tested by this repository.
- Publicly documented products are active for every merchant.
- Sandbox capability counts are global constants.

## Extraction backlog

Prioritize provider-specific OpenAPI schemas, deeper callback payloads, cancel/refund lifecycle and response codes; then Refund Service, Kirim DOKU, Card, Paylater, Partner, FlexiBill, Wallet and settlement. Update operation JSON, product guide, routing, source audit and tests in the same change.


## New extraction controls (2026-11-29)

- `docs/ai/operation-extraction-standard.md` defines the minimum contract evidence required before any record can be marked full.
- `docs/workflows/notification-lifecycle.md` captures notification acknowledgement, retry schedule, authenticity, idempotency, Checkout-specific failure semantics and Kirim DOKU callback-specific behavior.
- `docs/workflows/check-status.md` records Non-SNAP Check Status, SNAP VA and Direct Debit/E-Wallet Check Status, plus the blocked Kirim DOKU Check Status request.
- `docs/workflows/checkout-cancel-order.md` documents Checkout cancellation eligibility, activation and the incomplete response contract.
- `docs/workflows/non-snap-card-refund.md` documents the card refund/void contract, original request ID selection and partial/multiple refund lifecycle.
- `docs/ai/response-code-register.md` captures product-scoped error handling rules.
- `docs/ai/interoperability-test-plan.md` separates local synthetic vectors, official examples and actual merchant Sandbox evidence.
- `tools/sync_sources.py` and the weekly source-sync workflow snapshot the two official llms indexes and open a review PR when links change.

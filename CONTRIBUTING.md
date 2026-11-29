# Contributing to the DOKU Rust AI knowledge base

This repository is an AI-oriented documentation and code-reference corpus, not an executable Rust SDK.

## Contribution rules

1. Use current official DOKU documentation as the source of truth.
2. Link exact source pages for every endpoint, field, signature, response and callback claim.
3. Do not guess paths, channel IDs, required fields, response codes or merchant entitlements.
4. Keep Non-SNAP, SNAP B2B token RSA, SNAP symmetric HMAC-SHA512, SNAP asymmetric RSA transaction, legacy API and MCP authentication distinct.
5. Use evidence states accurately: DISCOVERED, DOCUMENTED, SPEC_EXTRACTED, RUST_EXAMPLE, TESTED_SANDBOX, VERIFIED, MERCHANT_SPECIFIC, UNKNOWN or ARCHIVED.
6. Update catalog/endpoints.yml and docs/coverage.md for every newly extracted operation.
7. Update docs/official-reference-index.md and catalog/official-pages.yml when official pages change.
8. Add per-product guides under docs/products and end-to-end workflows under docs/workflows.
9. Add Rust patterns under reference/rust only when tied to a confirmed endpoint/protocol.
10. Keep secrets, real customer data and cardholder data out of every file.
11. Do not bulk-copy DOKU documentation; add original summaries, minimal examples and source links.
12. Record source URL, date checked and inconsistencies.

## Endpoint extraction checklist

- [ ] Product/provider and protocol identified.
- [ ] Exact method/path/base URL captured.
- [ ] Required and optional headers documented.
- [ ] Credentials and token prerequisites captured.
- [ ] Request/response schema and constraints extracted.
- [ ] Signature canonicalization and timestamp rule documented.
- [ ] Error codes and retry behavior captured.
- [ ] Notification, status, cancellation, refund and expiry mapped.
- [ ] Sandbox procedure and test evidence recorded.
- [ ] Rust type/example points to the exact spec.

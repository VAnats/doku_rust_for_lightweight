# Operation extraction standard

This is the acceptance contract for moving an operation from discovery to implementation-ready knowledge. It applies to all provider-specific records in `catalog/operations.json`.

## Evidence is not completeness

- `DISCOVERED`: an indexed official source exists; no request contract may be generated.
- `SPEC_EXTRACTED`: known facts such as method/path/protocol have been transcribed. This is not a completeness claim.
- `NEEDS_CONFIRMATION`: official documentation conflicts or leaves a critical field ambiguous. Production request generation is blocked.
- `TESTED_SANDBOX`: a sanitized request/response or callback has been exercised against the merchant's enabled Sandbox profile.
- `VERIFIED`: the complete contract has current official source evidence and passing local interoperability plus Sandbox evidence.

Keep `status` and `schema_coverage` separate. Do not set `schema_coverage: full` merely because a method and path are known.

## Required extraction record

Every operation should be checked against these sections. Use explicit `unknown`, `not documented`, or `needs confirmation` markers rather than guessing.

### 1. Identity and access

- Product, provider, operation ID, direction (merchant-to-DOKU or DOKU-to-merchant).
- HTTP method, exact relative path, sandbox/production host, API version.
- SNAP service code, channel ID, partner/client identifiers, merchant feature/credential prerequisites.
- Authentication/signature protocol ID and exact source.

### 2. Request contract

- Header names, required/conditional/optional status, wire types, format, length, enums and uniqueness constraints.
- Complete nested request-body schema: required properties, types, nullability, formats, limits, patterns and conditional rules.
- Exact serialization/canonicalization requirements for signing. Record whether body is empty, minified, or byte-for-byte raw.
- Source request example and a sanitized fixture. Preserve strings that look numeric when the source declares them as strings.
- Query parameters and path parameters, including encoding rules.

### 3. Response contract

- HTTP status behavior and complete response body structure.
- Required, optional and conditional fields with types and formats.
- Success, pending, failed, expired, cancelled, refunded and not-found examples where published.
- Provider-specific omissions and differences between response variants.
- Correlation identifiers required for later query/refund/cancel.

### 4. Lifecycle and operational behavior

- Notification/callback method, headers, signature verification, payload schema and acknowledgement response.
- Check-status method/path, required query/body fields, status mapping and availability delay.
- Cancel/expire and refund operation paths, prerequisites, limits, partial/multiple refund behavior and response states.
- Idempotency keys, duplicate semantics, request-ID uniqueness scope and timeout reconciliation.
- Retry policy separately for merchant API requests and DOKU-to-merchant notifications. Never transpose one into the other.
- Settlement/reconciliation timing when documented.

### 5. Errors

- HTTP status, DOKU response/case code, message, field-level meaning and operation scope.
- Retryability classification: never retry, retry after reconciliation, or bounded retry only when idempotency is established.
- Separate transport failures, HTTP failures and business declines.
- Do not infer global error semantics from one product's error table.

### 6. Evidence and test status

- Exact official page URL(s), page title, source index, date checked and the section/heading used.
- Preserve source conflicts in `docs/ai/source-inconsistencies.md` until resolved.
- Fixture IDs for request, response, signature and webhook samples.
- Local deterministic test result and Sandbox test run ID/date, sanitized environment profile label and outcome.
- Never commit credentials, private keys, access tokens, customer data, full PAN, or unredacted personal information.

## Criteria for schema_coverage = full

All applicable request, response, error and lifecycle sections above must be populated from current source material. Conditional and provider-specific branches must be explicit. The fixture set must cover at least one positive response and every documented pending/error/terminal variant relevant to the operation. Signature and webhook verification must pass local vectors. Sandbox evidence is required before using `TESTED_SANDBOX` or `VERIFIED`.

If any applicable contract section is undocumented or has an unresolved contradiction, keep coverage `partial` or `partial_blocked`. A page title, endpoint count, method/path, or example JSON alone is insufficient.

## Extraction order

1. Existing partial records with high implementation value: complete request/response fields, check status, notifications, cancel/refund and error mapping.
2. Discovery-only provider pages already in the official API index.
3. Adjacent platform APIs (Partner, Refund Service, Kirim DOKU, Billing, Wallet, Settlement).
4. Legacy/archive sources only after confirming they remain supported for the target merchant.

Update the operation record, product/workflow guide, context route, fixtures, tests, coverage note and source evidence together.

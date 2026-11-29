# DOKU source audit

Last index review: 2026-11-29

## Current upstream indexes

- Developer API index: https://developers.doku.com/llms.txt
- DOKU Docs index: https://docs.doku.com/llms.txt

Both indexes were opened during this knowledge-base pass. They provide the page discovery list and expose Markdown source pages. Both sites also state that agents can read/search the documentation through their GitBook MCP endpoints.

## Pages inspected in detail during this pass

| Page | What was extracted |
|---|---|
| Get Started with DOKU API | Source strategy, Sandbox-first guidance |
| Non-SNAP request signature | Canonical fields, request target, POST digest |
| Non-SNAP response signature | Response timestamp, request target, digest and verification |
| SNAP symmetric signature | HMAC-SHA512 canonical formula and access-token component |
| SNAP asymmetric signature | RSA signature formula distinct from symmetric mode |
| SNAP B2B token | Token path, service code, headers, body, response fields and timestamp prose |
| DOKU Checkout backend | Create payment path, basic request fields, payment method selection |
| SNAP QRIS | Six operations, known paths, request headers, selected schemas and source inconsistencies |

## Known source inconsistencies requiring caution

1. SNAP B2B token timestamp: the prose describes UTC ISO8601 UTC+0, while a sample request header shows +07:00. Do not silently choose one for production.
2. SNAP QRIS Payment OpenAPI excerpt: the required array lists amount.value/currency as top-level required values while the property schema nests value/currency under amount; qrContent is also represented inside additionalInfo. This must be clarified against a current DOKU source contract before production request construction.
3. Not every provider-specific API page has been fully extracted into catalog/endpoints.yml. Those entries are DISCOVERED and must not be presented as SPEC_EXTRACTED.

## Next extraction queue

- All 13 SNAP Virtual Account bank guides.
- SNAP E-Wallet DANA, i.saku, OVO and ShopeePay.
- SNAP Direct Debit Allo, BRI, CIMB and Mandiri.
- Non-SNAP card sub-guides, e-Wallet, Paylater, Jenius Pay and convenience stores.
- B2B2C token and Check Status.
- Kirim DOKU and Refund Service operations.
- FlexiBill, Partner API, Sub Account, Embedded Wallet and Settlement operations.
- Every product update page with effective dates.

## Evidence discipline

A discovered source link is not an endpoint specification. Update the status only after checking the individual page and extracting method, path, headers, schemas, response codes, webhook behavior and lifecycle.


## Additional operation pages inspected on 2026-11-29

- BCA, BRI, Mandiri, BNI, Permata, CIMB and BSI SNAP VA: shared Create VA path/service code; DGPC/MGPC, notification and status lifecycle; BCA DIPC/Delete/Update and open/variable amount schema.
- SNAP DANA: no-binding one-time redirect flow, request fields and payment/refund operation paths.
- SNAP OVO: account binding, balance inquiry, SALE vs RECURRING, refund and unbinding paths.
- SNAP Allo Bank Direct Debit: binding, balance inquiry, payment, refund, notification and unbinding paths.
- DOKU Docs index: current product operations and product updates through November 2026.

Known limitations remain: some embedded OpenAPI extracts are inconsistent or pages unavailable. The catalogue marks these honestly instead of extrapolating a sibling provider's schema.


## Additional source extraction on 2026-11-29 - Non-SNAP O2O

- O2O overview: Aggregator/Direct models, Alfa vs Indomaret capabilities, DGPC/MGPC/DIPC differences, BIN requirements, FIX BILL-only rule and reusable_status.
- Alfa Group: DGPC POST, MGPC POST, DIPC inbound POST inquiry, PATCH update/cancel, request headers, required fields, response fields, DIPC status-to-HTTP mapping and payment notification distinction.
- Indomaret: only O2O channel name/version and Direct model extracted from overview; its individual provider page was inaccessible, therefore the operation remains DISCOVERED.

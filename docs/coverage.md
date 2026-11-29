# Knowledge-base coverage and evidence status

This repository is a documentation/code-reference corpus for AI-assisted Rust development, not an executable SDK. Coverage is measured by source discovery and extraction, not by Cargo modules.

## Evidence definitions

| Status | Meaning |
|---|---|
| DISCOVERED | The page/operation is listed in an upstream DOKU index and the source link is catalogued |
| DOCUMENTED | The source page was read and its product behavior summarized |
| SPEC_EXTRACTED | Method, path, headers, schema fields and/or lifecycle were transcribed from the source |
| RUST_EXAMPLE | An illustrative Rust pattern exists; it has not necessarily been run against DOKU |
| TESTED_SANDBOX | Tested against DOKU Sandbox with merchant credentials; credentials are never stored in this repository |
| VERIFIED | Independent test evidence confirms compatibility with the official contract |
| MERCHANT_SPECIFIC | Requires merchant activation, contract, key registration, channel ID or configuration |
| UNKNOWN | Not established by evidence currently available |
| ARCHIVED | Only legacy/archived documentation is available |

## AI instruction coverage

| Resource | Status |
|---|---|
| Root agent instructions | DOCUMENTED |
| GitHub Copilot instructions | DOCUMENTED |
| Cursor rules | DOCUMENTED |
| Claude Code instructions | DOCUMENTED |
| Product decision tree | DOCUMENTED |
| Protocol selection guide | DOCUMENTED |
| Rust implementation playbook | DOCUMENTED |
| Payment lifecycle | DOCUMENTED |
| Webhook playbook | DOCUMENTED |
| Production safety guide | DOCUMENTED |
| Prompt template | DOCUMENTED |

## Extracted technical specifications

| Product/operation | Evidence | Notes |
|---|---|---|
| Non-SNAP request signature | SPEC_EXTRACTED | Header components, canonical order, POST digest and target |
| Non-SNAP response signature | SPEC_EXTRACTED | Response-Timestamp and raw response digest |
| SNAP symmetric transaction signature | SPEC_EXTRACTED | HMAC-SHA512; access token in canonical string |
| SNAP asymmetric transaction signature | SPEC_EXTRACTED | RSA; canonical string has no access-token component |
| SNAP B2B token | SPEC_EXTRACTED | Method/path/body/headers/token fields; timestamp prose/sample mismatch noted |
| DOKU Checkout create payment | SPEC_EXTRACTED | Method/path/basic fields and full body areas |
| SNAP QRIS six operations | SPEC_EXTRACTED | All six paths and key request/header facts; one B2B2C schema inconsistency noted |
| SNAP VA Create VA for BCA/BRI/Mandiri/BNI/Permata/CIMB/BSI | SPEC_EXTRACTED | Shared path/service code explicitly checked on seven bank pages |
| BCA VA Direct Inquiry/Delete/Update | SPEC_EXTRACTED | BCA-only paths; do not extrapolate to other banks |
| DANA SNAP E-Wallet payment | SPEC_EXTRACTED | Payment path, mandatory body fields, redirect response and notification |
| OVO SNAP E-Wallet | SPEC_EXTRACTED | Binding, balance, payment, refund and unbinding paths; SALE vs RECURRING |
| Allo Bank Direct Debit | SPEC_EXTRACTED | Binding, balance, payment, refund and unbinding paths |
| Alfa O2O DGPC/MGPC/DIPC and PATCH update/cancel | SPEC_EXTRACTED | Paths, key request fields, DIPC statuses and HTTP mapping extracted |
| Indomaret O2O | DISCOVERED | Direct model and channel/version known; detailed provider schema not extracted |

## Discovered but not fully extracted endpoint families

| Family | Current evidence |
|---|---|
| SNAP Virtual Account: 13 banks | DISCOVERED; each individual bank contract still requires extraction |
| SNAP E-Wallet: DANA, i.saku, OVO, ShopeePay | DISCOVERED; provider-specific flows summarized from index; schemas need extraction |
| SNAP Direct Debit: Allo, BRI, CIMB, Mandiri | DOCUMENTED at high level; endpoint schemas need extraction |
| Non-SNAP Card / e-Wallet / Paylater / Digital Banking / Convenience Store | DISCOVERED; individual operation schemas need extraction |
| Refund Service and Kirim DOKU | DISCOVERED; detailed schemas/auth need extraction |
| Partner API | DISCOVERED; detailed schemas/auth need extraction |
| FlexiBill / Account Billing / DOKU Biller | DISCOVERED; detailed schemas/auth need extraction |
| PayChat | DISCOVERED; distinguish product workflow from REST API |
| Embedded Wallet / Sub Account | DISCOVERED; API and version-specific details need extraction |
| Settlement APIs | DISCOVERED; operation details need extraction |
| DOKU MCP Server | DOCUMENTED at integration-boundary level; exact tools/auth must be read from current guide. Maintainer Sandbox observation: 32 channels / 7 categories on 2026-11-29; account-specific snapshot only |

## Dashboard / no-integration products

Payment Link, Digital Catalog, Customer Static VA, dashboard QRIS, Virtual Terminal, merchant onboarding, team management, reports and mobile applications are documented products. They must not be represented as REST endpoints unless a separate official API specification exists.

## Source inconsistencies recorded

1. SNAP B2B token: prose says UTC ISO8601 UTC+0, while sample header displays +07:00. Confirm with current DOKU source/support before Production.
2. SNAP QRIS Payment OpenAPI excerpt: required fields and nested properties are inconsistent. Obtain a current complete schema or DOKU confirmation before implementing.
3. Some product docs expose only overview and provider guides; a provider being listed is not a universal entitlement or API guarantee.

## What is NOT claimed

- This repository is not a production SDK.
- No payment transaction has been created by this knowledge base.
- Rust reference snippets are not claimed as tested against DOKU.
- A generic request pattern is not a complete endpoint implementation.
- A page link is not proof that every field/path has been extracted.

## Next extraction priorities

1. All SNAP VA provider pages.
2. B2B2C token and each SNAP E-Wallet page.
3. SNAP Direct Debit provider schemas.
4. Non-SNAP Card subflows and payment providers.
5. Check Status, response code catalogue and notification payloads.
6. Refund Service and Kirim DOKU.
7. FlexiBill/Partner/Wallet/Settlement/MCP endpoint schemas.
8. Current DOKU product updates with effective dates.

# Official-source inconsistency register

Last checked: 2026-11-29. This file records cases where DOKU's own public pages/examples do not establish one safe implementation value. Never silently choose one side.

| ID | Product / field | Conflicting source statements | Required AI behavior |
|---|---|---|---|
| SRC-001 | SNAP B2B token timestamp | B2B page request header sample shows `+07:00`; prose says UTC ISO8601 UTC+0 and gives a UTC conversion example. | Keep timestamp rule as NEEDS_CONFIRMATION. Ask DOKU/merchant for the currently accepted format before production. |
| SRC-002 | SNAP QRIS B2B2C Payment body | The embedded OpenAPI required list and visible property nesting disagree about `amount.value`, `amount.currency` and `qrContent`. | Do not emit a final request body. Retrieve the current downloadable schema or get DOKU confirmation. |
| SRC-003 | Allo Bank Account Unbinding path | Endpoint table shows `/direct-debit/v1/registration-account-unbinding`; embedded OpenAPI reference uses `/direct-debit/core/v1/registration-account-unbinding`. | Treat path as NEEDS_CONFIRMATION. Do not select one from the source snippets alone. |
| SRC-004 | Alfa O2O `reusable_status` type | Sample JSON uses boolean `true/false`; table labels the field type as `number` while listing boolean values. | Keep value semantics true/false but do not claim schema type is settled; confirm against current API validation. |
| SRC-005 | BCA VA `X-TIMESTAMP` format | BCA page states merchant local time and displays `yyyy-MM-ddTHH:mm:ssZ`; generic QRIS guide explicitly shows a zone-offset pattern `...ZD`. | Timestamp formatting is endpoint-specific. Do not copy QRIS timestamp formatting to BCA VA. |
| SRC-006 | Kirim DOKU Check Status request body | The embedded OpenAPI required array lists `beneficiaryAccountNumber` and `beneficiaryBankCode`, but the visible `postCheckStatusRequest` schema properties excerpt does not define them. | Keep request body blocked. Retrieve the downloadable OpenAPI file or obtain DOKU confirmation before coding. |

## Source URLs

- SNAP B2B token: https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/get-token-api/b2b.md
- SNAP QRIS: https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/qris.md
- Allo Bank Direct Debit: https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/direct-debit/allo-bank-direct-debit.md
- Alfa Group O2O: https://developers.doku.com/accept-payments/direct-api/non-snap/convenience-store/alfa-group.md
- BCA Virtual Account: https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/bca-virtual-account.md
- Kirim DOKU Check Status: https://developers.doku.com/payout/kirim-doku/check-status.md

When an inconsistency is resolved, update this table, the exact operation record, the product guide and tests together. Preserve the old observation in source audit history.

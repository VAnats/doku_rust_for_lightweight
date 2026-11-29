# DOKU no-integration and dashboard products

These products are discoverable in DOKU Docs but must not automatically be treated as HTTP APIs. An AI assistant should explain the dashboard/customer workflow unless a distinct public endpoint specification is linked.

## Payment Link

Official guide:
https://docs.doku.com/accept-payments/no-integration-products/payment-link.md

Typical merchant flow:
1. Activate Payment Link service.
2. Create a link in the DOKU dashboard with the product/order, amount, expiry and enabled payment methods.
3. Copy/share the hosted payment URL with the customer.
4. Track the transaction in dashboard/reporting.
5. Use configured notification or reporting flow for fulfilment.

Features and restrictions can change. DOKU's current update index lists Payment Link CCE and Dynamic Currency Conversion. These are Payment Link product behaviors; do not assume they alter Checkout REST request fields.

## Digital Catalog

Official guide:
https://docs.doku.com/accept-payments/no-integration-products/digital-catalog.md

The catalog flow is dashboard-oriented: create catalog, manage items, share/order page, place an order and manage orders. The current update index documents per-product custom fields. Do not invent public catalog CRUD endpoints unless DOKU publishes an API contract.

## Customer Static VA

Official guide:
https://docs.doku.com/accept-payments/no-integration-products/customer-static-va.md

Customer Static VA is a static payment-code product rather than the same flow as transaction-specific dynamic VA. Check activation, bank coverage, customer assignment and reconciliation in current docs. The July 2026 update index reports enhancements; inspect that changelog before assuming current behavior.

## Dashboard QRIS

Official guide:
https://docs.doku.com/accept-payments/no-integration-products/qris.md

Dashboard QRIS can be an operational product. Do not confuse it with SNAP QRIS API operations (generate/query/refund/decode/payment/cancel). If the user asks to create a QR through a REST API, use the SNAP QRIS API only if the merchant has that integration enabled.

## Virtual Terminal

Official guide:
https://docs.doku.com/accept-payments/no-integration-products/virtual-terminal.md

Treat as dashboard/manual transaction tooling unless a dedicated API page is available. Never infer Virtual Terminal REST endpoints from card API paths.

## AI routing rule

For Payment Link, Digital Catalog, Customer Static VA, dashboard QRIS and Virtual Terminal:
- ask whether the user wants dashboard workflow or API integration;
- check for a dedicated API page before generating HTTP code;
- distinguish static product setup from dynamic API payment creation;
- make no assumptions about account access, service activation or operator permissions.

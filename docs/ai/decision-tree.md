# DOKU product and integration decision tree

Use this tree before selecting an endpoint.

## Hosted payment page

Choose DOKU Checkout when the merchant wants DOKU to host the payment page and present activated payment methods. The backend creates a Checkout session and receives a payment URL.

Source: https://developers.doku.com/accept-payments/doku-checkout/integration-guide/backend-integration.md

## Merchant-owned payment UI

Choose Direct API. Then inspect the exact channel page to determine whether it uses SNAP, Non-SNAP or a provider-specific legacy contract.

- Virtual Account: select the bank's SNAP VA guide.
- QRIS: distinguish generate, query, refund, decode, payment and cancel operations.
- E-Wallet: select provider and mode (one-time, tokenized, recurring, binding).
- Direct Debit: select bank and tokenization vs recurring scheme.
- Cards: select Payment Page, Host-to-Host or DOKU JS and assess PCI scope.
- Paylater, digital banking and convenience store: follow the current provider-specific Non-SNAP guide where applicable.

## Money-out operations

Check Kirim DOKU, Domestic Payouts, Payout Link, Refund Service and Cash Out. Do not treat these as one API. Their credentials, authentication, request, callback, limits and operations may differ.

## Recurring billing and invoicing

Check Account Billing, Billing Recurring Registration, DOKU Biller, Subscription and Billing, FlexiBill and PayChat / Send WhatsApp Message. Determine whether the task is a REST API, batch upload, dashboard setting or WhatsApp workflow. Do not assume new FlexiBill and older Account Billing schemas are identical.

## Wallet, sub-account and partner platform

Check Embedded Wallet, Sub Account V1 vs V2, account management, collect and route, deposit system, fund oversight and Partner API. These are separate platform domains, not checkout extensions.

## AI agent operation

Use DOKU MCP Server. Treat MCP as a separate tool transport and authentication model. Do not reuse REST Client ID/Secret signing or an MCP API Key for another service unless the official guide explicitly says so.

## No API integration

Payment Link, Digital Catalog, dashboard QRIS, Customer Static VA, Virtual Terminal and many merchant-management operations may be dashboard/no-integration products. Document the merchant workflow and user action; do not invent a REST endpoint.

## Required answer output

Always state the selected product and why, the exact endpoint page, protocol and credentials, request sequence, notification/status handling, and any merchant-specific or unknown facts.

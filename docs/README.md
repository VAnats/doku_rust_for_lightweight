# DOKU integration handbook

This handbook maps the DOKU product landscape to implementation flows and to the Rust modules in this repository. It is an engineering guide, not a verbatim mirror of DOKU's documentation. The official source pages are linked throughout and collected in the [reference index](official-reference-index.md).

## 1. Pick the integration surface

| Integration style | Use it when | Main DOKU surface |
|---|---|---|
| Hosted checkout | You want one integration and a DOKU-hosted payment page | DOKU Checkout |
| Direct API | You own the payment UI and channel-specific UX | Direct API, SNAP or Non-SNAP |
| No-integration tools | Operations team wants to create payment links, catalogs or static QRIS from dashboard | Payment Link, Digital Catalog, QRIS, Customer Static VA |
| Payout / treasury | You send funds to customer or partner bank accounts | Domestic Payouts, Kirim DOKU, payout/refund services |
| Recurring billing | You invoice customers repeatedly or manage subscriptions | FlexiBill, Account Billing, Subscription and Billing |
| Wallet / platform | You manage balances, sub-accounts, funds or routing | Embedded Wallet, Sub Account |
| AI-assisted integration | An agent discovers and invokes DOKU payment tools | DOKU MCP Server |

A dashboard product is not necessarily an API endpoint. The no-integration products are covered as operational workflows and linked to their official manuals; this crate does not invent HTTP methods for them.

## 2. Standard payment lifecycle

1. Create the order in the merchant system and allocate a unique invoice/reference number.
2. Select an activated DOKU product and payment method.
3. Create a payment through Checkout or the appropriate Direct API endpoint.
4. Persist the DOKU response and the merchant-side reference before showing payment instructions.
5. Present only the returned payment URL, VA number, QR content, app redirect, or other documented customer instruction.
6. Accept the asynchronous notification and verify its signature.
7. Validate merchant reference, amount, currency, channel and transaction state against the stored order.
8. Process duplicate notifications idempotently.
9. Where the outcome is uncertain, call the relevant Check Status API after the interval documented for that product.
10. Fulfil the order only after a verified successful status; retain audit information for refunds, expiry and disputes.

## 3. Choose a protocol

- **Non-SNAP** uses request metadata (Client-Id, Request-Id, Request-Timestamp, Request-Target) and a Base64 SHA-256 digest for POST bodies. The signature is HMAC-SHA256 with the merchant Secret Key and the HMACSHA256= prefix.
- **SNAP** uses an RSA-signed B2B token request (client_id|timestamp) and HMAC-SHA512 for transactional calls. The transaction signature hashes the compact JSON body and incorporates the access token.
- **Checkout** uses the Non-SNAP signature family for the documented create-payment endpoint.

Read [Authentication and signatures](authentication-signatures.md) before building any new endpoint.

## 4. Set up credentials

Obtain the Client ID and Secret Key for the environment from DOKU Dashboard. SNAP B2B additionally requires the merchant RSA key pair and key registration/activation as described by DOKU. Treat Sandbox and Production credentials as separate identities.

Use a secret manager or deployment environment variables. Private keys should be loaded from a protected file/secret mount, not copied into source files or logs.

## 5. Rust client mapping

| Module | Responsibility |
|---|---|
| config | Environment, credentials, timeout |
| signature::non_snap | Non-SNAP canonical message, digest and HMAC |
| signature::snap | SNAP HMAC and RSA B2B token signature |
| client::DokuClient | HTTP transport, Checkout and generic signed requests |
| webhook | Notification signature verification |

The crate intentionally accepts generic Serde payloads. DOKU has a large set of channel-specific fields and merchant configuration variants; typed endpoint models should be added from verified current specifications, not guessed from a channel name.

## 6. Documentation and change control

Use [official-reference-index.md](official-reference-index.md) to locate the official page for each surface. Use [coverage.md](coverage.md) to distinguish what this crate currently implements from what remains documentation-only or roadmap work.

When DOKU updates an API:
- record the source URL and the date checked;
- capture the HTTP method, path, headers, request schema, response schema, errors and notification lifecycle;
- add a fixture/test for the exact canonical signature;
- add a typed request/response wrapper only when the schema is stable and sourced;
- preserve the generic request method for newly added fields;
- update the coverage matrix.

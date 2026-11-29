# DOKU integration production safety

## Before coding

- Confirm merchant country and legal entity/region.
- Confirm product and each payment channel activation.
- Confirm Sandbox and Production credential sets are separate.
- Confirm RSA public-key registration where required.
- Confirm additional credentials/scopes for MCP, Refund Service, Payout, Wallet, Partner or Billing.
- Confirm amount limits, transaction currencies, expiry, fee and settlement behavior from current docs.

## During API calls

- Use TLS verification.
- Generate unique identifiers as required by each API.
- Sign exact body bytes and exact request target.
- Do not log authorization/signature headers, access tokens or private keys.
- Treat timeout after a money-moving POST as an unknown outcome.
- Do not retry unknown payment/refund/payout outcomes until reconciled.
- Verify response signature where documented.
- Validate DOKU response codes independently of HTTP status.

## Webhooks

Require HTTPS, verify against raw body, protect against replay/duplicates, validate amount/currency/merchant/order, persist event and state change atomically, use durable async fulfilment and keep processing auditable.

## Payment card data

Do not collect or store PAN/CVV unless the merchant's specific acquiring arrangement and PCI DSS scope explicitly permit it. Prefer hosted Checkout or DOKU tokenization. Never log cardholder data.

## Financial operations

Refund, payout, cash-out, hold/release and wallet fund movement need authorization, limits/approval controls, immutable audit records, idempotency/concurrency controls, balance/settlement reconciliation and alerts for ambiguous outcomes.

## Go-live

Use Sandbox scenarios for every active channel. Then perform a controlled merchant Production smoke test under DOKU-approved arrangements. Confirm notification delivery, status query, cancellation/refund where applicable, transaction reports and settlement records. A successful create-payment response alone does not prove end-to-end readiness.

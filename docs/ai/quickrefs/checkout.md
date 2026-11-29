# DOKU Checkout — quick reference

**Use case:** DOKU-hosted payment page. Backend creates a session and receives a hosted payment URL; customer completes payment at DOKU.

**Operation:** POST \`/checkout/v1/payment\` on \`https://api-sandbox.doku.com\` or \`https://api.doku.com\`.

**Protocol:** Non-SNAP. Sign Client-Id, Request-Id, Request-Timestamp, Request-Target and POST Digest using HMAC-SHA256 as specified in the Non-SNAP guide.

**Minimum request fields:**
- \`order.amount\`: IDR numeric integer without decimals; max length 12.
- \`order.invoice_number\`: unique merchant reference; max64 (some card acquirers max30; KKI has character restrictions).
- \`payment.payment_due_date\`: optional minutes, default60.

Full body can include currency, callbacks, customer/address data, line items, payment method types and additional info; source conditions vary by payment method. Do not invent optional/required fields.

**Lifecycle:** create session -> store payment URL and DOKU IDs -> redirect -> verify server-side notification/status -> fulfil idempotently. Redirect alone is not payment proof.

**Source:** https://developers.doku.com/accept-payments/doku-checkout/integration-guide/backend-integration.md
**Related:** https://developers.doku.com/accept-payments/doku-checkout/order-and-notification-handling.md

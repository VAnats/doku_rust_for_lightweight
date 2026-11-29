# DOKU notification lifecycle

This is a cross-product baseline. Always inspect the operation/provider's exact notification page before implementing a signature verifier or payload DTO.

## Delivery and acknowledgement

DOKU's Retry Notification guide states that the merchant notification URL must return HTTP 2xx to acknowledge receipt. If it does not, DOKU makes up to three delivery attempts, stopping after a successful acknowledgement. The published intervals from the original attempt are 30 minutes, 6 hours and 12 hours. The gap between retries is 30 minutes, 5 hours 30 minutes and 6 hours respectively.

This schedule describes **DOKU delivery of notifications to the merchant**. It is not a retry policy for merchant-initiated payment, refund, payout or token API requests.

Recommended handler sequence:

1. Read and retain the exact raw body bytes and relevant headers.
2. Verify the signature using the notification's own protocol and exact endpoint path.
3. Validate the event's correlation identifiers.
4. Insert the event into a durable inbox using the provider event/request ID as an idempotency key.
5. Return 2xx promptly after durable acceptance.
6. Process business logic asynchronously; make every transition idempotent.

Do not return 2xx before durable acceptance if the event could otherwise be lost. Do not hold the HTTP request open while performing unrelated network calls or long-running business operations.

## Authenticity and payload parsing

The Non-SNAP notification best-practice guide describes request signature verification using the incoming Client-Id, Request-Id, Request-Timestamp, merchant Notification URL path as Request-Target, and a Base64 SHA-256 Digest of the raw JSON body. The components are joined in the documented line-based canonical form and signed with HMAC-SHA256 using the merchant secret. The header value is prefixed with `HMACSHA256=`.

SNAP notifications are not automatically interchangeable with Non-SNAP notifications. The SNAP sample page groups VA, Direct Debit and E-Wallet examples and shows provider-specific structures. For example, an OVO SNAP binding notification describes HMAC-SHA512 verification using a SNAP-style canonical string. Select the verifier from the exact notification contract; do not infer it from the transaction request's product label alone.

Parse JSON permissively: ignore unknown fields so additive DOKU payload changes do not break old integrations. Keep known fields strongly typed where the source guarantees them.

## Event semantics

The generic notification best-practice guide identifies `transaction.status` values `SUCCESS` and `FAILED`. It includes a specific Checkout caveat: ignore a `FAILED` transaction status for DOKU Checkout because a customer may still switch to another payment method. Do not apply this exception to unrelated products without source evidence.

Duplicate notifications are possible. Persist processed event identifiers and make state updates idempotent. A repeated callback must not create duplicate orders, refunds, fulfilments or ledger entries.

## Operational observability

Record, with secrets and PII redacted:

- provider/product and notification family;
- receipt timestamp and DOKU event/request ID;
- signature verification result and key version label;
- correlation reference and resulting internal state transition;
- acknowledgement status and processing outcome.

Expose metrics for signature failures, duplicate deliveries, durable-inbox failures, processing lag and repeated delivery. Provide a dead-letter/replay path that preserves idempotency.

## Official sources

- Retry schedule: https://developers.doku.com/get-started-with-doku-api/notification/retry-notification.md
- Notification best practices and Non-SNAP signature construction: https://developers.doku.com/get-started-with-doku-api/notification/best-practice.md
- SNAP notification examples: https://developers.doku.com/get-started-with-doku-api/notification/http-notification-sample-for-snap.md
- Non-SNAP notification examples: https://developers.doku.com/get-started-with-doku-api/notification/http-notification-sample-non-snap.md

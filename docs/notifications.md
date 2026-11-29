# Notifications, webhooks and reconciliation

DOKU notifications are server-to-server events. A browser callback, customer screenshot or front-end success page must never be treated as the only payment proof.

## Configure the notification URL

Register the HTTPS notification URL in DOKU Dashboard or through the applicable integration configuration. Ensure the endpoint is reachable from DOKU and can handle retries. Store the raw body and relevant headers before parsing when operationally appropriate.

Official reference pages distinguish SNAP and Non-SNAP notification samples and describe retry behavior, best practices and URL overrides.

## Processing algorithm

1. Read the raw request body without modifying or re-serializing it.
2. Capture all signature-related headers and the exact request path/query.
3. Validate the signature using the protocol and product-specific formula.
4. Validate timestamp freshness and reject stale/replayed events according to a defined policy.
5. Validate merchant/order identifiers, amount, currency and payment channel against the persisted order.
6. Deduplicate by DOKU event/request identifier and persist the event before side effects.
7. Apply only valid state transitions. A late pending notification must not downgrade a paid order.
8. Acknowledge promptly with the HTTP response prescribed by DOKU.
9. Process fulfilment asynchronously using an outbox/job queue.
10. Reconcile uncertain or missing events using the matching Check Status API.

## Rust verification helper

~~~rust
use doku_rust::webhook::verify_non_snap_notification;

let valid = verify_non_snap_notification(
    client_id,
    request_id,
    request_timestamp,
    request_target,
    raw_body,
    signature,
    secret_key,
)?;

if !valid {
    // Reject the notification; do not mark the order paid.
}
~~~

The helper verifies the Non-SNAP HMAC. The application must still implement freshness checks, replay/idempotency storage, payload validation and state transitions.

For SNAP, the generic verifier requires the exact signed components. Confirm the callback specification for the channel; do not assume every SNAP callback sends the same headers as the transaction request.

## Idempotency

DOKU's idempotency guidance and unique request identifiers protect against duplicate API requests and notification retries. Implement two layers:

- **Outbound:** stable merchant transaction identifier, unique request ID per API attempt, and documented idempotency key/field where supported. Never generate a new invoice for a retry of the same logical order.
- **Inbound:** unique constraint on the notification/event identifier plus a transaction-state guard. Duplicate delivery must return a successful acknowledgement without repeating fulfilment.

Do not blindly retry non-idempotent payment or refund requests after a timeout. First query status or use the product's documented idempotency mechanism.

## Status reconciliation

DOKU publishes separate status endpoints and timing notes for Non-SNAP, SNAP and Checkout. Use the page for the channel you integrated. Preserve both the status received in a notification and the result of status inquiry in the audit log.

## Sources

- [Notification overview](https://developers.doku.com/get-started-with-doku-api/notification)
- [SNAP notification sample](https://developers.doku.com/get-started-with-doku-api/notification/http-notification-sample-for-snap)
- [Non-SNAP notification sample](https://developers.doku.com/get-started-with-doku-api/notification/http-notification-sample-non-snap)
- [Notification best practices](https://developers.doku.com/get-started-with-doku-api/notification/best-practice)
- [Retry notification](https://developers.doku.com/get-started-with-doku-api/notification/retry-notification)
- [Idempotency request](https://developers.doku.com/get-started-with-doku-api/idempotency-request)
- [SNAP Check Status](https://developers.doku.com/get-started-with-doku-api/check-status-api/snap)

# DOKU notification / webhook playbook

## Inbound request pipeline

1. Terminate HTTPS at a trusted edge.
2. Read exact raw request bytes before JSON parsing.
3. Capture protocol-specific headers: signature, client/partner, request/event ID, timestamp, request target and token/context where documented.
4. Enforce body size and content-type limits.
5. Verify signature using exact product contract.
6. Check timestamp freshness if signed timestamp exists.
7. Deduplicate using the documented stable event/request/transaction ID.
8. Parse into channel-specific typed payload.
9. Validate merchant, transaction reference, amount, currency, channel and expected state.
10. Persist event and state transition atomically.
11. Enqueue fulfilment/downstream effects.
12. Return the acknowledgement required by DOKU for that notification endpoint.

## Do not

- Re-serialize JSON before calculating a digest that must use raw bytes.
- Trust notification fields before signature validation.
- Trust a browser redirect as payment proof.
- Process the same event twice.
- Allow a late pending event to downgrade a paid order.
- Fulfil before validating merchant reference and amount.
- Assume SNAP and Non-SNAP notification headers are identical.
- Assume every SNAP notification uses the same transaction signature algorithm without checking its channel page.

## Suggested idempotency record

Store provider, product/channel, event/request ID, DOKU transaction ID, merchant invoice/reference, received timestamp, raw-body hash, signature result, event type/status and processing result. Enforce a database uniqueness constraint on provider + event ID. If event ID is absent, use a documented stable composite key and record that fallback.

## State machine

Model event arrival separately from payment state. Payment state transitions must be explicit and monotonic. Generic example states may include pending, paid, failed, expired, cancelled, partially_refunded, refunded and disputed, but DOKU's exact values differ by product.

## Sources

- https://developers.doku.com/get-started-with-doku-api/notification.md
- https://developers.doku.com/get-started-with-doku-api/notification/http-notification-sample-for-snap.md
- https://developers.doku.com/get-started-with-doku-api/notification/http-notification-sample-non-snap.md
- https://developers.doku.com/get-started-with-doku-api/notification/best-practice.md
- https://developers.doku.com/get-started-with-doku-api/notification/retry-notification.md

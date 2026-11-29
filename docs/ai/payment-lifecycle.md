# Payment lifecycle and system behavior

The exact API sequence and status names depend on the selected DOKU product.

## Create payment

1. Create the merchant-side order and stable unique invoice/reference.
2. Confirm product and channel activation.
3. Select environment and matching credentials.
4. Build the endpoint-specific request.
5. Generate unique request/external reference following channel rules.
6. Sign exact request using selected protocol.
7. Send API request and retain raw response bytes and relevant headers.
8. Verify response signature where required.
9. Persist DOKU identifiers, customer instructions, expiry and response.
10. Present the payment URL, VA, QR, redirect or other instruction returned by DOKU.

## Customer payment

Customer action can occur in a bank app, e-wallet, card 3DS page, QRIS scanner, convenience store or DOKU-hosted Checkout. Each method has different UX and settlement timing. Redirect completion does not prove funds settled.

## Notification

Notification is asynchronous and may be retried. Authenticate raw body, validate business identifiers, persist event idempotently and return the acknowledgement required by that product's notification contract.

## Status inquiry

Use the Check Status operation documented for the same product/protocol. Do not substitute Checkout status API for SNAP VA inquiry or assume all channels share a status model.

## Fulfilment

Transition the merchant order only after verified successful payment. Keep fulfilment separate from notification acknowledgement; use a durable queue/outbox where possible.

## Cancellation and expiry

Cancellation may only be available before payment or for selected products. Expiry and notification types vary. Preserve terminal states and do not reopen expired/paid orders after late pending events.

## Refund and reversal

Refund is a separate financial operation. Validate original transaction identity, allowed amount, remaining refundable balance, eligibility window and authorization policy. Track refund status separately. Accepted refund request does not necessarily mean completed refund.

## Reconciliation

Keep three distinct dimensions:
- transaction state: payment status;
- settlement state: whether/when funds settled;
- merchant order state: whether the business fulfilled the order.

Use DOKU status inquiry, transaction report and settlement report as separate sources.

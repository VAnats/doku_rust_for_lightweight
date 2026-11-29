# Non-SNAP Card Refund

## Endpoint

- Method: `POST`
- Sandbox: `https://api-sandbox.doku.com/cancellation/credit-card/refund`
- Production: `https://api.doku.com/cancellation/credit-card/refund`
- Protocol: Non-SNAP HMAC-SHA256 request signature.
- Headers: `Client-Id`, `Request-Id`, `Request-Timestamp`, `Signature`, `Content-Type: application/json`.

## Request

Required fields:
- `order.invoice_number`
- `payment.original_request_id`
- `refund.amount` (numeric)

The Request-Id is state-sensitive:
- If the card transaction was captured, pass the Capture Request-Id.
- If it was not captured, pass the Authorize Request-Id.

Do not substitute the current refund request's Request-Id for the original transaction reference.

## Refund modes and lifecycle

| Type | Timing | Amount |
|---|---|---|
| `VOID` | Before settlement | Must equal original order amount |
| `PARTIAL_REFUND` | After settlement | Less than original order amount |
| `FULL_REFUND` | After settlement | Equal to original order amount |
| `MANUAL_PARTIAL_REFUND` | Manual DOKU Refund Ops | Partial amount |
| `MANUAL_FULL_REFUND` | Manual DOKU Refund Ops | Full amount |

Partial and multiple refunds are supported. The cumulative refund amount cannot exceed the original transaction total. Manual refunds are handled by DOKU Refund Ops and may take several days.

## Response and errors

Success response includes:
- `order.invoice_number`
- `payment.original_request_id`
- `refund.amount`
- `refund.type`
- `refund.status` (`SUCCESS` or `FAILED`)
- Optional `refund.message` and `refund.approval_code`

Error response example uses `error.code`, `error.message` and `error.type`; an example code is `PAYMENT_FAILED` when the requested total refund exceeds the original transaction amount.

Verify the DOKU response Signature using Non-SNAP response-signature canonicalization and the exact raw response body bytes. Do not trust only the HTTP status.

## Product availability

- Cards Aggregator: documented void/refund flow is available.
- Cards Direct: availability depends on the acquiring bank. Online refund may not be supported and a manual refund may be necessary.

Confirm merchant and acquirer eligibility before exposing the operation.

## Official sources

- https://developers.doku.com/accept-payments/direct-api/non-snap/card/refund.md
- https://developers.doku.com/get-started-with-doku-api/signature-component/non-snap/signature-component-from-request-header.md
- https://developers.doku.com/get-started-with-doku-api/signature-component/non-snap/signature-componen-from-response-header.md

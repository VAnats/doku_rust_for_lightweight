# Non-SNAP Card Refund — quick reference

**Method/path:** `POST /cancellation/credit-card/refund`

**Hosts:** Sandbox `https://api-sandbox.doku.com`; production `https://api.doku.com`.

**Protocol/headers:** Non-SNAP HMAC-SHA256. `Client-Id`, `Request-Id`, `Request-Timestamp`, `Signature: HMACSHA256=<Base64>`, `Content-Type: application/json`.

**Required body:**
- `order.invoice_number`
- `payment.original_request_id`
- `refund.amount` (numeric)

**Original request ID:** if captured, use the Capture Request-Id; if not captured, use the Authorize Request-Id.

**Refund types:**
- `VOID`: before settlement; amount equals original order amount.
- `PARTIAL_REFUND`: after settlement; amount less than original total.
- `FULL_REFUND`: after settlement; amount equals original total.
- `MANUAL_PARTIAL_REFUND`, `MANUAL_FULL_REFUND`: handled manually by DOKU Refund Ops and may take several days.

**Lifecycle:** multiple/partial refunds are allowed until cumulative refund reaches the original transaction amount. Do not exceed original total.

**Response:** `refund.type`, `refund.status` (`SUCCESS`/`FAILED`), amount; optional message and approval_code. Error object uses `error.code`, `error.message`, `error.type`. Verify Non-SNAP response Signature using the exact raw response bytes.

**Availability:** Cards Aggregator supports void/refund. Cards Direct availability depends on the acquiring bank; online refund may not be offered.

**Sources:** https://developers.doku.com/accept-payments/direct-api/non-snap/card/refund.md and the Non-SNAP request/response signature guides.

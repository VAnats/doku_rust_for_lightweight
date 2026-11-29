# Non-SNAP Check Status — quick reference

**Method/path:** `GET /orders/v1/status/{order.invoice_number_or_request_id}`

**Hosts:** Sandbox `https://api-sandbox.doku.com`; production `https://api.doku.com`.

**Identifier:** original `order.invoice_number` or `Request-Id` from payment creation. No request body.

**Signature:** Non-SNAP HMAC-SHA256 GET form. Canonical lines: `Client-Id`, `Request-Id`, `Request-Timestamp`, `Request-Target`. No Digest for GET. Timestamp is UTC ISO 8601 UTC+0. Use the exact path as Request-Target.

**Timing:** the Non-SNAP guide says to query after 60 seconds after payment completion.

**Statuses:** `PENDING`, `SUCCESS`, `FAILED`, `EXPIRED`, `REFUNDED`, `TIMEOUT`, `REDIRECT`. Finality and action are channel-dependent. The page marks `FAILED` as non-final; do not collapse all channels into one state machine.

**Response:** similar to notification and varies by channel. Fields may be omitted. Load only the provider-specific schema when generating a DTO.

**Sources:** https://developers.doku.com/get-started-with-doku-api/check-status-api/non-snap.md and https://developers.doku.com/get-started-with-doku-api/signature-component/non-snap/signature-from-api-get-method.md

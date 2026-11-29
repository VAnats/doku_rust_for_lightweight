# DOKU Checkout Cancel Order — quick reference

**Method/path:** `POST /checkout/v3/cancellations`

**Hosts:** Sandbox `https://api-sandbox.doku.com`; production `https://api.doku.com`.

**Protocol/headers:** Non-SNAP HMAC-SHA256; `Client-Id`, `Request-Id`, `Request-Timestamp` (UTC ISO 8601 UTC+0), `Signature`, `Content-Type: application/json`.

**Required body:**
- `order.invoice_number`: invoice number used to create the Checkout URL.
- `payment.original_request_id`: original `Request-Id` used to create the Checkout URL.
- `note`: required text note for data synchronization.

**Eligibility:** only unpaid orders before Checkout URL expiration. Paid or expired orders cannot be cancelled.

**Supported channels:** Bank Transfer / VA (excluding BTN, BNC, BPD and OCBC) and QRIS. Cards, convenience stores, eWallet, Direct Debit, Paylater, KKI and Digital Banking are listed as unsupported.

**Activation:** not enabled by default. Dashboard: Settings > Checkout Appearance > System Settings > Order Settings > Activate cancellation of unpaid orders.

**Result:** cancelled orders appear in Checkout Order Report as `CANCELLED`. The page does not publish a response body schema or detailed success/error mapping; do not invent one.

**Source:** https://developers.doku.com/accept-payments/doku-checkout/order-and-notification-handling/cancel-order-api

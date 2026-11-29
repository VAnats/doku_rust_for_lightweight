# DOKU Checkout Cancel Order

## Contract

- Method: `POST`
- Sandbox: `https://api-sandbox.doku.com/checkout/v3/cancellations`
- Production: `https://api.doku.com/checkout/v3/cancellations`
- Protocol: Non-SNAP HMAC-SHA256.
- Required body:
  - `order.invoice_number`: invoice number used to generate the Checkout URL.
  - `payment.original_request_id`: original request ID used to generate the Checkout URL.
  - `note`: required text note for data synchronization.

## Eligibility and merchant activation

The feature is not enabled by default. Merchant must activate **Order Cancellation** in Dashboard > Settings > Checkout Appearance > System Settings > Order Settings.

Only unpaid Checkout orders can be cancelled before the Checkout URL expires. Paid or expired transactions cannot be cancelled.

Published channel matrix:
- Supported: Bank Transfer / VA (excluding BTN, BNC, BPD and OCBC) and QRIS.
- Unsupported: Convenience Store, Cards, eWallet, Direct Debit, Paylater, Karu Kredit Indonesia and Digital Banking.

Do not rely on a global “Checkout cancel enabled” assumption. The merchant's feature activation and the exact payment channel both matter.

## Response and reconciliation

The Cancel Order API page does not define the success response body or a detailed response-code table. The page says cancelled orders appear in Checkout Order Report with state `CANCELLED`.

Do not treat a successful HTTP transport response alone as proof of cancellation if the endpoint's response body is not available in the contract. Reconcile against the Checkout Order Report/status or the supported Check Status flow before making irreversible local state transitions.

## Source

https://developers.doku.com/accept-payments/doku-checkout/order-and-notification-handling/cancel-order-api

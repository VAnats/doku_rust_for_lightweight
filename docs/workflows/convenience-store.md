# Workflow: Non-SNAP Convenience Store / Online-to-Offline

## Pick the integration model

- DGPC: DOKU generates the payment code and stores it.
- MGPC: merchant generates the payment code and registers it with DOKU.
- DIPC: merchant owns the payment code and responds to DOKU's real-time inquiry.

For each transaction, choose exactly one model. Obtain a BIN from DOKU for MGPC/DIPC. Confirm provider settlement model and activation.

## Alfa DGPC / MGPC

1. Create merchant order and unique invoice number.
2. Choose DGPC or MGPC.
3. Generate Non-SNAP headers and HMACSHA256 signature.
4. POST to the endpoint for the selected mode.
5. Store payment_code, timestamps and payment-instruction links.
6. Display payment_code/how_to_pay_page to customer.
7. Receive Non-SNAP payment notification.
8. Verify signature and reconcile invoice, amount and status.
9. Handle PATCH update/cancel when required.

DGPC path: /alfa-online-to-offline/v2/payment-code.
MGPC path: /alfa-online-to-offline/v2/merchant-payment-code.

## Alfa DIPC

1. Generate merchant-side payment code (max 20 digits).
2. Register Sandbox and Production Inquiry URLs with DOKU.
3. Verify inbound DOKU inquiry signature before parsing.
4. Locate bill and check paid/expired/existing state.
5. Return correct HTTP status and signed response based on inquiry status.
6. Wait for actual payment notification and process it idempotently.

Statuses: success, decline, billing_already_paid, billing_was_expired, billing_not_found, invalid_signature. They map to HTTP 200, 400, 400, 400, 404 and 401 respectively per Alfa guide.

## Indomaret

The O2O overview says Indomaret is Direct model only and uses channel name indomaret-online-to-offline version v2. Open the provider-specific page before generating its body or callback implementation; do not reuse Alfa schema automatically.

Official sources:
- https://developers.doku.com/accept-payments/direct-api/non-snap/convenience-store.md
- https://developers.doku.com/accept-payments/direct-api/non-snap/convenience-store/alfa-group.md
- https://developers.doku.com/accept-payments/direct-api/non-snap/convenience-store/indomaret.md

# Workflow: DOKU Checkout

1. Confirm Checkout is activated and determine allowed payment methods in Dashboard.
2. Create the merchant order and unique invoice number.
3. Build POST /checkout/v1/payment body.
4. Generate Non-SNAP request signature.
5. Send to Sandbox or Production host matching the credentials.
6. Persist returned DOKU references and payment URL.
7. Redirect customer to returned payment URL.
8. Receive notification and verify source/identity/signature as documented.
9. Query status if notification is delayed or result ambiguous.
10. Fulfil only after confirmed success.
11. Handle expired and cancel flows separately.

Important constraints from the backend guide: amount is IDR integer without decimals, invoice number length/character limits vary by channel, payment_due_date is minutes with default 60.

Read:
https://developers.doku.com/accept-payments/doku-checkout/integration-guide/backend-integration.md
https://developers.doku.com/accept-payments/doku-checkout/order-and-notification-handling/cancel-order-api.md

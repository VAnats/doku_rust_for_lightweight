# DOKU Checkout

DOKU Checkout is the hosted payment-page integration. Your backend creates a payment session and receives a payment URL; the customer completes payment on the DOKU-hosted flow.

## Create payment

- Method: POST
- Sandbox: https://api-sandbox.doku.com/checkout/v1/payment
- Production: https://api.doku.com/checkout/v1/payment
- Signature family: Non-SNAP

A minimal request documented by DOKU:

~~~json
{
  "order": {
    "amount": 20000,
    "invoice_number": "INV-2026-0001"
  },
  "payment": {
    "payment_due_date": 60
  }
}
~~~

The order amount is IDR integer without decimal places. The invoice number is a merchant-generated unique reference. Follow the current channel-specific length and character restrictions: DOKU documents stricter constraints for some card/acquirer integrations.

## Rust

~~~rust
let request = serde_json::json!({
    "order": {
        "amount": 20000,
        "invoice_number": "INV-2026-0001"
    },
    "payment": { "payment_due_date": 60 }
});

let response = client.create_checkout_payment(&request).await?;
~~~

The current helper returns the DOKU JSON response. Persist the returned identifiers and payment URL according to the latest Checkout response schema. Treat the response as untrusted data until validated and persisted.

## Lifecycle

1. Create an internal order before making the API call.
2. Use a unique invoice number and unique request ID.
3. Store the Checkout response and payment URL.
4. Redirect or present the URL to the customer.
5. Configure the DOKU notification URL.
6. Verify notifications server-side and update the internal order idempotently.
7. Reconcile pending/unknown transactions with the relevant status endpoint.

A success redirect is a user-experience signal, not proof of payment. The notification and status result are the authoritative integration signals.

## Related Checkout configuration

The official Checkout documentation also covers:
- supported payment methods and channel activation;
- Checkout settings and customer data collection;
- last-used payment channels;
- automated email notifications;
- order status, expired notification, cancellation and abandoned-cart recovery;
- card tokenization and Google Pay;
- promotion configuration and Google Analytics campaign attribution.

Those are distinct Checkout capabilities. Do not infer that the create-payment endpoint automatically enables them; configure and test them as described in the linked official pages.

## Sources

- [Checkout integration guide](https://developers.doku.com/accept-payments/doku-checkout/integration-guide)
- [Backend integration](https://developers.doku.com/accept-payments/doku-checkout/integration-guide/backend-integration)
- [Frontend integration](https://developers.doku.com/accept-payments/doku-checkout/integration-guide/frontend-integration)
- [Simulate payment and notification](https://developers.doku.com/accept-payments/doku-checkout/integration-guide/simulate-payment-and-notification)
- [Order and notification handling](https://developers.doku.com/accept-payments/doku-checkout/order-and-notification-handling)

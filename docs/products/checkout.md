# DOKU Checkout - product guide

## Product behavior

DOKU Checkout is a hosted checkout experience. The merchant backend creates a payment session and receives a hosted payment URL. The frontend sends the customer to that URL; DOKU hosts the payment-method selection/payment experience according to merchant activation and checkout configuration.

## Core backend endpoint

- Method: POST
- Path: /checkout/v1/payment
- Sandbox host: https://api-sandbox.doku.com
- Production host: https://api.doku.com
- Protocol: Non-SNAP HMAC-SHA256

Source: https://developers.doku.com/accept-payments/doku-checkout/integration-guide/backend-integration.md

## Minimal request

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

Required basic fields:
- order.amount: IDR integer without decimal, max length 12.
- order.invoice_number: merchant-generated unique reference, max length 64; card acquirer can constrain to 30; KKI disallows symbols.
- payment.payment_due_date: optional minutes, default 60.

## Full request areas

The source's full request example demonstrates:
- order.currency, callbacks, language, redirect/retry/abandoned-cart controls and line_items;
- payment type and payment_method_types;
- customer profile;
- shipping and billing address;
- additional_info, including allowed tenor and notification override fields in the example.

Do not assume every property is accepted or required for every payment channel. Inspect nested field constraints and method-specific requirements.

## Supported method types shown in source example

The backend guide lists examples including Virtual Account, Credit Card, Convenience Store, Direct Debit BRI, ShopeePay, OVO, DANA, QRIS, Akulaku, Kredivo and Indodana. This list is not equivalent to a universal live availability guarantee. Dashboard activation and merchant restrictions still apply.

## Lifecycle

1. Create an internal order.
2. Create Checkout payment with unique invoice number.
3. Store returned payment URL and DOKU identifiers.
4. Redirect customer to DOKU.
5. Process notification server-side.
6. Verify payment status; do not trust redirect alone.
7. Fulfil order idempotently.
8. Use cancellation/status/expired notification according to the dedicated Checkout docs.

## Additional features

The developer docs separately describe supported payment methods, checkout settings, customer information collection, last-used payment method, email notifications, order status, expired notifications, abandoned-cart recovery, cancel order API, tokenization, Google Pay, promotions and GA campaign tracking.

## AI extraction checklist

Before generating Rust code, extract the exact response body, payment URL location, response signature requirement, notification schema, cancel request, Check Status request, supported payment method type values and any customer/address constraints from the linked current pages.

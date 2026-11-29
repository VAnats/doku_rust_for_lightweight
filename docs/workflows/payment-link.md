# Workflow: DOKU Payment Link

Payment Link is a no-integration product unless a separate API contract is provided.

1. Confirm the merchant wants a dashboard-created link rather than a custom Rust API integration.
2. Confirm Payment Link service is activated and permitted payment methods are configured.
3. Create the link through the DOKU dashboard according to the official guide.
4. Set amount, description, validity and available methods as supported by the product.
5. Share the hosted URL with the customer.
6. Reconcile status through dashboard/report/notification facilities configured for the merchant.
7. Fulfil only when payment status is verified.

Official guide:
https://docs.doku.com/accept-payments/no-integration-products/payment-link.md

Do not invent a REST endpoint for Payment Link. Review current CCE/DCC changes separately; they do not automatically imply a Checkout API change.

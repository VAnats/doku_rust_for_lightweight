# Workflow: recurring billing and subscriptions

1. Determine which product is provisioned: Account Billing, Billing Recurring Registration, DOKU Biller, Subscription and Billing or FlexiBill.
2. Read its authentication guide.
3. Determine customer consent and enrollment flow.
4. Create subscription/recurring registration only after consent.
5. Generate/inquire bill using product-specific fields.
6. Process recurring payment result and webhook.
7. Support cancellation, expiry, retry/delinquency and invoice/receipt.
8. Reconcile each billing period and prevent duplicate charges.

Dashboard FlexiBill and developer API billing pages may describe different products and protocols. Do not assume matching names imply matching endpoints.

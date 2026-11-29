# Billing, FlexiBill and PayChat

## Developer API references

- Account Billing: https://developers.doku.com/flexibill/account-billing.md
- Batch Upload: https://developers.doku.com/flexibill/account-billing/batch-upload.md
- Billing Recurring Registration: https://developers.doku.com/flexibill/account-billing/billing-recurring-registration.md
- DOKU Biller and Response Code: https://developers.doku.com/flexibill/doku-biller.md
- Subscription and Billing: https://developers.doku.com/flexibill/subscription-and-billing.md
- Authentication: https://developers.doku.com/flexibill/subscription-and-billing/authentication.md
- Generate Bill: https://developers.doku.com/flexibill/subscription-and-billing/generate-bill.md
- Create Subscription: https://developers.doku.com/flexibill/subscription-and-billing/create-subscription.md
- Inquiry Bill: https://developers.doku.com/flexibill/subscription-and-billing/inquiry-bill.md
- Webhook Payload: https://developers.doku.com/flexibill/subscription-and-billing/webhook-payload.md
- Send WhatsApp Message: https://developers.doku.com/paychat-api/send-whatsapp-message.md

## Current product documentation

The newer docs portal has FlexiBill activation, subscription/billing, bulk subscription, WhatsApp portal, view billing, collection/plan, customer/merchant initiated subscription, subscription detail, cancellation, webhooks, invoice/receipt, member center, account billing and billing portal.

PayChat docs cover WhatsApp Business activation/management, Accept Order events and Bill Broadcast. These are product and dashboard workflows, not automatically equivalent to developer REST endpoints.

## AI implementation guidance

Determine whether the user's task is Account Billing API, Subscription and Billing API, DOKU Biller, FlexiBill dashboard, PayChat, or Send WhatsApp Message. These are different services. Extract credentials, auth, recurring consent, subscription state machine, billing schedule, invoice lifecycle, notification and cancellation separately. Never invent recurring charge permissions.

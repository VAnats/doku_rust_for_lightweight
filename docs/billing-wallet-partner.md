# Billing, Wallet, Partner and PayChat products

This page groups the non-core payment products present in DOKU's official documentation index. Each family has its own onboarding, authentication, request model, event schema and merchant entitlement.

## FlexiBill / Account Billing / Subscription and Billing

The API reference includes Account Billing, batch upload, recurring registration, DOKU Biller, subscription and billing authentication, bill generation, subscription creation, bill inquiry and webhook payload documentation. The newer DOKU Docs portal also includes FlexiBill activation, subscriptions, billing, WhatsApp portal workflows, invoice/receipt, member center and account billing.

A Rust module should not be implemented until the merchant confirms which FlexiBill variant is provisioned and the current request/response schemas are captured. Recurring payment requires explicit customer consent, lifecycle handling and cancellation support.

## PayChat and WhatsApp APIs

DOKU Docs describes PayChat, WhatsApp Business activation/management, Accept Order events, bill broadcast, reports and transactions. The developer API index separately lists Send WhatsApp Message. These are not interchangeable. Confirm the exact PayChat service and API credentials before integrating.

## Wallet as a Service

The official docs cover Embedded Wallet, Sub Account, Sub Account V1/V2, Account Management, Collect and Route, Deposit System, Fund Oversight, Dashboard and Reports, and FAQ.

These products can involve balances, ledgers, routing and fund movement. Do not model a wallet balance as an ordinary payment status. Use append-only ledger entries, reconciliation and explicit balance inquiry APIs where applicable.

## Partner API

The API reference lists Check Requirements, Generate Token, Upload File, Business Registration, Create Business Lite and Get Business Data. These APIs are onboarding/partner workflow operations rather than customer checkout endpoints. Follow the Partner API's own token, file constraints, validation and error schema.

## Rust status

These product families are part of the documentation map but are not implemented as typed crate modules in this initial release. The current transport primitives may be reused only if the official page confirms the same signature family. Keep separate credentials and authorization scopes when DOKU issues them.

## Sources

- [FlexiBill developer API](https://developers.doku.com/flexibill/account-billing)
- [Subscription and Billing API](https://developers.doku.com/flexibill/subscription-and-billing)
- [PayChat API](https://developers.doku.com/paychat-api/send-whatsapp-message)
- [PayChat product](https://docs.doku.com/subscription-and-billing/paychat)
- [Embedded Wallet](https://developers.doku.com/wallet-as-a-service/embedded-wallet)
- [Sub Account](https://developers.doku.com/wallet-as-a-service/sub-account)
- [Partner API](https://developers.doku.com/partnership/partner-api)

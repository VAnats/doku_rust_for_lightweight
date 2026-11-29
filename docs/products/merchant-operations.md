# DOKU merchant onboarding and operations

DOKU Docs includes non-API workflows that affect whether an API integration can function. An AI coding assistant should treat them as prerequisites and operational context, not as endpoints to invent.

## Account and business onboarding

Main sources:
- https://docs.doku.com/get-started/create-account.md
- https://docs.doku.com/get-started/activate-business.md
- https://docs.doku.com/get-started/manage-business.md

Relevant tasks include account creation, business activation, resubmission of rejected data, team member management, service activation, payment-method enablement, integration setup, business data updates and user account security.

A public API method being documented does not prove that a merchant has been approved or activated for it.

## Payment method activation

Source:
https://docs.doku.com/get-started/manage-business/manage-payment-methods.md

Before an integration can use a payment channel, check merchant region, onboarding state, service activation, bank/acquirer approval and required configurations. The channel list exposed by an API or MCP tool is merchant-specific; public documentation does not imply entitlement.

## Integration setup and webhook configuration

Sources:
- https://docs.doku.com/get-started/manage-business/set-up-integration.md
- https://docs.doku.com/get-started/manage-business/set-up-integration/webhook-payment-notification.md
- https://docs.doku.com/get-started/manage-business/set-up-integration/simulate-transactions.md

The merchant configures notification URLs and uses Sandbox simulation. Keep the endpoint, credential set and test results separated between Sandbox and Production.

## Finance and reports

Sources:
- https://docs.doku.com/get-started/manage-business/manage-finances.md
- https://docs.doku.com/get-started/manage-business/manage-reports.md
- https://docs.doku.com/accept-payments/finance-and-settlement.md

Dashboard finance operations include refunds, disputes, custom settlement, split settlement, hold/release, analytics, transaction reports and settlement reports. These reports are useful for reconciliation but they are not automatically the same as a public API.

## Promotions and multiple brands

DOKU Docs includes promo setup and multiple-brand management. These can affect Checkout display and merchant configuration. Read the exact product-specific page before assuming the setting is available to an API integration.

## AI guidance

When a Rust integration fails with product-not-enabled, channel-not-available or account/merchant authorization errors, do not change signing blindly. Check dashboard activation, merchant onboarding, region, service approval and credential/environment alignment.

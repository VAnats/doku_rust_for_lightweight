# SNAP E-Wallet and Direct Debit - extracted provider contracts

The current developer index lists DANA, i.saku, OVO and ShopeePay for SNAP E-Wallet; Allo Bank, BRI, CIMB and Mandiri for SNAP Direct Debit.

## Shared environment and signing context

The inspected E-Wallet and Direct Debit pages use Sandbox host https://api-sandbox.doku.com and Production host https://api.doku.com. They require SNAP B2B token and SNAP symmetric HMAC-SHA512. Common headers include X-TIMESTAMP, X-SIGNATURE, X-PARTNER-ID, X-EXTERNAL-ID and Authorization. Some operations may need extra headers such as X-DEVICE-ID and conditional X-IP-ADDRESS. Follow the operation schema.

## DANA SNAP E-Wallet

Source: https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/e-wallet/dana.md

DANA supports one-time payment without account binding/card registration. The merchant calls payment to get a redirect URL for customer completion on DANA.

| Property | Value |
|---|---|
| Method | POST |
| Path | /direct-debit/core/v1/debit/payment-host-to-host |
| Flow | One-time redirect payment |
| Signature | SNAP symmetric HMAC-SHA512 |
| Token | B2B access token |

Published OpenAPI request facts:
- Required: partnerReferenceNo, amount and urlParam.
- partnerReferenceNo: invoice/reference string, max 64.
- urlParam required fields: url, type and isDeepLink.
- urlParam.type must be PAY_RETURN.
- urlParam.isDeepLink is Y/N.
- urlParam.url is merchant return URL, max 255.
- amount.value is decimal string with two decimal places; currency required.
- validUpTo is optional payment URL expiry.
- pointOfInitiation optional values include app, pc or mweb.
- additionalInfo.channel must be EMONEY_DANA_SNAP.
- additionalInfo.orderTitle and supportDeepLinkCheckoutUrl are optional.

Response requires responseCode, responseMessage and webRedirectUrl. Use webRedirectUrl for customer redirect. DOKU sends an HTTP notification after payment completion.

DANA also documents a refund endpoint: POST /direct-debit/core/v1/debit/refund. Its request requires originalPartnerReferenceNo, partnerRefundNo, refundAmount and additionalInfo; inspect the full OpenAPI before constructing it.

## OVO SNAP E-Wallet

Source: https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/e-wallet/ovo.md

OVO supports One-Time Payment and Recurring Payment. Both require account tokenization/binding first. Binding includes the customer phone number, and the customer verifies with OTP and PIN. One OVO account can be bound to one customer on one merchant.

| Operation | Method | Path |
|---|---|---|
| Account binding | POST | /direct-debit/core/v1/registration-account-binding |
| Balance inquiry | POST | /direct-debit/core/v1/balance-inquiry |
| Payment | POST | /direct-debit/core/v1/debit/payment-host-to-host |
| Refund | POST | /direct-debit/core/v1/debit/refund |
| Account unbinding | POST | NEEDS_CONFIRMATION; table/OpenAPI path conflict |

Payment mode:
- One-time: paymentType SALE; each payment requires OTP/PIN confirmation and returns webRedirectUrl for customer redirect.
- Recurring: paymentType RECURRING; OTP/PIN is verified during account binding, not every scheduled payment. No webRedirectUrl is returned; the acquirer processes the payment and sends notification.

Balance Inquiry can check customer funds before payment. DOKU sends payment notification after processing. OVO's page documents online refund and customer-initiated account unbinding.

## Allo Bank Direct Debit

Source: https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/direct-debit/allo-bank-direct-debit.md

Allo Bank's guide describes a tokenization scheme and requires OTP and/or PIN for every payment.

| Operation | Method | Path |
|---|---|---|
| Account binding | POST | /direct-debit/core/v1/registration-account-binding |
| Balance inquiry | POST | /direct-debit/core/v1/balance-inquiry |
| Payment | POST | /direct-debit/core/v1/debit/payment-host-to-host |
| Refund | POST | /direct-debit/core/v1/debit/refund |
| Account unbinding | POST | /direct-debit/core/v1/registration-account-unbinding |

Binding uses the phone number registered to Allo Bank. One account can be bound to one customer on one merchant; customer verifies with OTP/PIN. Balance inquiry uses customer's token. Payment requires customer token and sufficient balance. Refund supports full and partial refund for a previous successful payment. The unbinding endpoint table shows /direct-debit/v1/registration-account-unbinding, while the embedded OpenAPI reference uses /direct-debit/core/v1/registration-account-unbinding. Do not choose either path until DOKU confirms the deployed route.

## Other listed providers

### i.saku and ShopeePay

Their official pages appear in the developer index but could not be retrieved in this source pass. Exact paths, schemas and flows are UNKNOWN until read:
- https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/e-wallet/i.saku.md
- https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/e-wallet/shopeepay.md

### BRI, CIMB and Mandiri Direct Debit

The index lists these banks. BRI and Mandiri have tokenization and recurring schemes; the index says CIMB requires OTP/PIN for every payment under tokenization. Exact endpoint paths, fields and callbacks need extraction from provider pages:
- https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/direct-debit/bri-direct-debit.md
- https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/direct-debit/cimb-direct-debit.md
- https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/direct-debit/mandiri-direct-debit.md

## Rust guidance

- Use provider-specific request and response structs.
- Keep customer token distinct from merchant B2B token.
- Do not treat payment redirect as proof of payment.
- Preserve monetary fields as strings when specified by source.
- Recurring debit requires provider-specific consent and authorization.
- Refund is separate from payment; accepted refund request is not proof that funds have been returned.

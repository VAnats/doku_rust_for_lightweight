# DOKU endpoint and operation catalogue for AI agents

This catalogue is a discovery map. Only operations with an explicit method/path below have been extracted from the linked official page in this knowledge-base pass. For every other operation, open its source page and extract method, path, headers and schemas before generating code. Do not fill UNKNOWN fields from guesses.

## Global API hosts

- Sandbox: https://api-sandbox.doku.com
- Production: https://api.doku.com

These hosts are used by several API families, but product-specific services can have another host. Confirm the exact endpoint page.

## Core authentication and account operations

| Operation | Method / path | Protocol | Source |
|---|---|---|---|
| SNAP B2B access token | POST /authorization/v1/access-token/b2b | RSA SHA256withRSA | [B2B token](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/get-token-api/b2b.md) |
| Non-SNAP request signing | Local cryptographic operation | HMAC-SHA256 | [Request signature](https://developers.doku.com/get-started-with-doku-api/signature-component/non-snap/signature-component-from-request-header.md) |
| Non-SNAP response verification | Local cryptographic operation | HMAC-SHA256 | [Response signature](https://developers.doku.com/get-started-with-doku-api/signature-component/non-snap/signature-componen-from-response-header.md) |
| SNAP B2B2C token | Exact operation in source | Token flow; inspect exact guide | [B2B2C token](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/get-token-api/b2b2c.md) |
| Retrieve payment credential | Exact operation in source | Product-specific | [Retrieve Payment Credential](https://developers.doku.com/get-started-with-doku-api/retrieve-payment-credential.md) |
| Check Status Non-SNAP | Exact operation in source | Non-SNAP | [Non-SNAP Check Status](https://developers.doku.com/get-started-with-doku-api/check-status-api/non-snap.md) |
| Check Status SNAP | Exact operation in source | SNAP | [SNAP Check Status](https://developers.doku.com/get-started-with-doku-api/check-status-api/snap.md) |

## DOKU Checkout

| Operation | Method / path | Notes |
|---|---|---|
| Create Checkout payment | POST /checkout/v1/payment | Returns the hosted payment URL in the response. Non-SNAP signature. |
| Cancel Checkout order | Read exact source page | Do not assume the operation is the same as SNAP channel cancellation. |
| Check Checkout status | Read Check Status / Checkout page | Use exact current schema and response state mapping. |
| Expired notification | Inbound webhook, not create-payment endpoint | Checkout-specific notification behavior. |

Sources:
- [Backend integration](https://developers.doku.com/accept-payments/doku-checkout/integration-guide/backend-integration.md)
- [Frontend integration](https://developers.doku.com/accept-payments/doku-checkout/integration-guide/frontend-integration.md)
- [Cancel Order API](https://developers.doku.com/accept-payments/doku-checkout/order-and-notification-handling/cancel-order-api.md)
- [Order and Notification Handling](https://developers.doku.com/accept-payments/doku-checkout/order-and-notification-handling.md)

Basic request fields extracted from official guide:
- order.amount: required number, IDR integer without decimal, maximum length 12.
- order.invoice_number: required string, maximum 64; card-acquirer requirement can reduce maximum to 30; KKI invoice numbers must not contain symbols.
- payment.payment_due_date: optional integer minutes, default 60.

A full Checkout request may include currency, callback URLs, language, auto_redirect, retry/abandoned-cart settings, line_items, payment_method_types, customer, shipping_address, billing_address and additional_info. Read the complete current guide for conditions and nested fields.

## SNAP QRIS - fully indexed operations

Source page: https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/qris.md

Common request headers for documented B2B QRIS calls:
- X-PARTNER-ID: merchant identifier issued by DOKU.
- X-TIMESTAMP: local timestamp with explicit offset; page gives format YYYY-MM-DDTHH:mm:ssZD.
- X-EXTERNAL-ID: numeric string, unique for the same day.
- X-SIGNATURE: SNAP symmetric HMAC-SHA512.
- Authorization: Bearer B2B access token.
- CHANNEL-ID: H2H for the documented QRIS integration.

For QRIS Payment B2B2C, the source additionally specifies Authorization-Customer: Bearer B2B2C token.

| Operation | Method | Exact path | Mode |
|---|---|---|---|
| Generate QRIS | POST | /snap-adapter/b2b/v1.0/qr/qr-mpm-generate | B2B |
| Query QRIS | POST | /snap-adapter/b2b/v1.0/qr/qr-mpm-query | B2B |
| Refund QRIS | POST | /snap-adapter/b2b/v1.0/qr/qr-mpm-refund | B2B |
| Decode QRIS | POST | /snap-adapter/b2b/v1.0/qr/qr-mpm-decode | B2B |
| Payment QRIS | POST | /snap-adapter/b2b2c/v1.0/qr/qr-mpm-payment | B2B2C |
| Cancel/expire QRIS | POST | /snap-adapter/b2b/v1.0/qr/qr-expire | B2B |

### Generate QRIS request

Required fields:
- partnerReferenceNo: string, maximum 64.
- amount: object with value and currency. For IDR, value is a decimal string ending in .00; the page pattern is ^\d{1,16}\.00$.
- merchantId: mall credential ID provided after QRIS registration approval, max 64.
- terminalId: alphanumeric, 3-16 characters.
- additionalInfo: required object with postalCode and feeType.
- additionalInfo.postalCode: numeric string, max 5.
- additionalInfo.feeType: enum 1 (No Tips).

Optional validityPeriod is an ISO 8601 expiry; page says default is 30 days if omitted.

Response includes responseCode, responseMessage, referenceNo, partnerReferenceNo, qrContent, terminalId and additionalInfo. Persist qrContent, DOKU reference and expiry before returning the QR to the customer.

### Query QRIS request

Required:
- originalReferenceNo: DOKU reference from Generate QRIS, max 64.
- originalPartnerReferenceNo: partner transaction reference, max 64.
- serviceCode: string, unique QRIS query service code 47, max 2.
- merchantId: registered merchant ID.

Response includes latestTransactionStatus, transactionStatusDesc, paidTime, amount, feeAmount and additionalInfo such as approvalCode and issuer details.

### Refund QRIS request

Required fields include originalPartnerReferenceNo, partnerRefundNo, refundAmount, reason, additionalInfo and merchantId. additionalInfo requires approvalCode. The source describes originalReferenceNo as an additional DOKU reference. Verify issuer refund support in current DOKU product documentation before sending refunds.

### Decode QRIS request

Required:
- partnerReferenceNo, max 64.
- qrContent, max 512; can be generated by DOKU or another PJSP, dynamic or static.
- scanTime in ISO 8601.

Decode response includes merchant identity/name, transactionAmount, feeAmount and merchantInfos. For H2H, merchantPAN and acquirerName are mandatory in merchantInfos.

### Payment QRIS request

The guide uses B2B2C endpoint and both B2B Authorization and Authorization-Customer. The embedded OpenAPI schema contains a potential inconsistency: required array lists partnerReferenceNo, amount, value, currency and qrContent, while the visible properties model amount as an object and qrContent inside additionalInfo. Treat the exact current schema/example and DOKU clarification as authoritative; do not silently invent a normalized body.

### Cancel QRIS

Required: partnerReferenceNo, referenceNo and merchantId. reason is optional, max 128. The operation expires a previously generated QR so it cannot be used for payment.

Simulator: https://sandbox.doku.com/qris-simulator/

## SNAP Virtual Account

Bank guides discovered in the official index:
- BJB
- Bank Sinarmas
- BCA
- BRI
- Mandiri
- BNI
- Permata
- Danamon
- CIMB
- BSI
- BNC
- BTN
- BSS

Each bank has a distinct source page and may expose different operation types, service/channel codes, field constraints and response behavior. Do not apply one bank's schema to another. Open the exact bank page and extract create VA, inquiry/status, payment notification and any refund/cancel behavior that the page documents.

Start at:
https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account.md

## SNAP E-Wallet

Provider guides:
- DANA: the index describes one-time payment without account binding.
- i.saku: inspect the provider guide for exact supported flow.
- OVO: one-time and recurring; guide says tokenization must complete before transactions.
- ShopeePay: inspect the provider guide for exact supported flow.

Do not assume these providers share the same binding, recurring or payment request fields.

Start at:
https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/e-wallet.md

## SNAP Direct Debit

Provider guides:
- Allo Bank: tokenization scheme, customer OTP/PIN verification for every payment.
- BRI: tokenization and recurring schemes.
- CIMB: tokenization scheme with OTP/PIN verification per payment.
- Mandiri: tokenization and recurring schemes.

Binding, OTP, token lifecycle, recurring debit, unbinding and refund must be extracted per provider.

Start at:
https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/direct-debit.md

## SNAP KKI CPTS

KKI CPTS has a separate Host-to-Host integration page. Treat its PAN/card handling and security requirements separately from standard SNAP VA/QRIS. Confirm PCI scope, key mode and exact transaction path before code.

Source:
https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/kartu-kredit-indonesia-cepat-secure-kki-cpts.md

## Non-SNAP payment families

| Family | Documented providers / features | Exact source |
|---|---|---|
| Card | Payment Page, Host-to-Host, DOKU JS, Refund, Tokenization, Mastercard ABU | [Card](https://developers.doku.com/accept-payments/direct-api/non-snap/card.md) |
| e-Wallet | OVO Push Payment, LinkAja | [e-Wallet](https://developers.doku.com/accept-payments/direct-api/non-snap/e-wallet.md) |
| Paylater | Akulaku, Kredivo, Indodana | [Paylater](https://developers.doku.com/accept-payments/direct-api/non-snap/paylater.md) |
| Digital Banking | Jenius Pay | [Digital Banking](https://developers.doku.com/accept-payments/direct-api/non-snap/digital-banking.md) |
| Convenience Store | Alfa Group, Indomaret | [Convenience Store](https://developers.doku.com/accept-payments/direct-api/non-snap/convenience-store.md) |

These are separate contracts. The source page determines request path, protocol, redirect, expiry, notification and status behavior. Cards also include a special custom-signature guide for selected MPI forward-message merchants and ABU is marked for PCI DSS merchants only.

## Refund Service

Documented operations:
- Health Check
- Initiate Refund
- Check Status Refund
- Void
- Notify

Source:
https://developers.doku.com/payout/refund-service.md

This is a separate product. Do not reuse card refund or QRIS refund payload/auth. The DOKU product update index includes a Refund Service passcode-authentication update; read current auth requirements.

## Kirim DOKU

Documented operations:
- Account Inquiry
- Balance Inquiry
- Transfer Bank
- Check Status
- Unpaid Notification
- Refund Notification

Source:
https://developers.doku.com/payout/kirim-doku.md

This is a payout/transfer domain, not a customer payment initiation API. Extract beneficiary/bank/account validation, balance, transfer idempotency, status and notification contracts separately.

## Partner API

Documented operations:
- Check Requirements
- Generate Token
- Upload File
- Business Registration
- Create Business Lite
- Get Business Data

Source:
https://developers.doku.com/partnership/partner-api.md

## FlexiBill / billing APIs

Developer reference operations:
- Account Billing
- Batch Upload
- Billing Recurring Registration
- DOKU Biller and Response Code
- Subscription and Billing Authentication
- Generate Bill
- Create Subscription
- Inquiry Bill
- Subscription Webhook Payload

Sources:
- https://developers.doku.com/flexibill/account-billing.md
- https://developers.doku.com/flexibill/subscription-and-billing.md

Newer product documentation has separate FlexiBill workflows, member center, account billing, billing portal and WhatsApp portal. Do not assume the dashboard and REST API docs describe the same integration.

## Finance, settlement and platform services

Documented developer API pages include Split Settlement, Custom Settlement Report, Hold and Release Settlement, Bulk Registration Bank, Sub Account V1/V2, Embedded Wallet, Partner API, Payout Link and Refund Service.

These may include REST endpoints, dashboard operations or product configuration pages. Read exact page before generating a request. Product/dashboard reference is not sufficient to infer an endpoint.

## Dashboard/no-integration products

Payment Link, Digital Catalog, Customer Static VA, dashboard QRIS, Virtual Terminal, merchant onboarding, reports, user/team management and DOKU mobile applications are documented products but are not automatically public REST APIs. Treat as operations/configuration unless a dedicated API reference says otherwise.

## Full discovery indexes

- Developer API: https://developers.doku.com/llms.txt
- DOKU Docs: https://docs.doku.com/llms.txt
- Local curated index: ../official-reference-index.md


## Additional endpoint contracts extracted on 2026-11-29

### SNAP Virtual Account
Seven bank pages explicitly show this Create VA contract: BCA, BRI, Mandiri, BNI, Permata, CIMB and BSI.
- POST /virtual-accounts/bi-snap-va/v1.1/transfer-va/create-va
- Service code 27.
- Headers: X-TIMESTAMP, X-SIGNATURE, X-PARTNER-ID, X-EXTERNAL-ID, CHANNEL-ID=H2H, Authorization with B2B token.
- Both DGPC and MGPC use the create route; payload schemas are bank-specific.

Sources:
- https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/bca-virtual-account.md
- https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/bri-virtual-account.md
- https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/mandiri-virtual-account.md
- https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/bni-virtual-account.md
- https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/permata-virtual-account.md
- https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/cimb-virtual-account.md
- https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/bsi-virtual-account.md

BCA-specific additional operations:
- Direct Inquiry: POST /virtual-accounts/bi-snap-va/v1.1/transfer-va/inquiry, service code 24.
- Delete: DELETE /virtual-accounts/bi-snap-va/v1.1/transfer-va/delete-va.
- Update: PUT /virtual-accounts/bi-snap-va/v1.1/transfer-va/update-va.
- Example inbound notification path: /v1.1/transfer-va/payment.
- Missing notification reconciliation: SNAP Check Status API.

BCA model facts: partnerServiceId (up to 8, example left-padded with spaces), customerNo (up to 20), virtualAccountNo (up to 28), virtualAccountName (1-255), totalAmount.value decimal string with two decimals, currency string, virtualAccountTrxType C/O/V, inquiryRequestId up to 30. For Open Amount (O), value is 0; for Bill Variable (V), send bill amount. The BCA payment notification requires partnerServiceId, customerNo, virtualAccountNo, virtualAccountName, trxId, paidAmount and additionalInfo. For DIPC, paymentRequestId must match inquiryRequestId.

### SNAP E-Wallet DANA
Source: https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/e-wallet/dana.md
- POST /direct-debit/core/v1/debit/payment-host-to-host.
- DANA one-time flow does not need account binding.
- Required body: partnerReferenceNo, amount, urlParam.
- urlParam fields: url, type=PAY_RETURN, isDeepLink=Y/N.
- additionalInfo.channel=EMONEY_DANA_SNAP.
- Response includes webRedirectUrl and notification follows payment.
- Refund path: POST /direct-debit/core/v1/debit/refund; inspect the complete refund schema before use.

### SNAP E-Wallet OVO
Source: https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/e-wallet/ovo.md
- Binding: POST /direct-debit/core/v1/registration-account-binding.
- Balance: POST /direct-debit/core/v1/balance-inquiry.
- Payment: POST /direct-debit/core/v1/debit/payment-host-to-host.
- Refund: POST /direct-debit/core/v1/debit/refund.
- Unbinding: POST /direct-debit/core/v1/registration-account-unbinding.
- Account tokenization is required before payment.
- SALE is one-time and requires OTP/PIN per transaction with webRedirectUrl.
- RECURRING is scheduled; OTP/PIN is handled at binding, and no webRedirectUrl is returned.

### SNAP Direct Debit Allo Bank
Source: https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/direct-debit/allo-bank-direct-debit.md
- Binding: POST /direct-debit/core/v1/registration-account-binding.
- Balance: POST /direct-debit/core/v1/balance-inquiry.
- Payment: POST /direct-debit/core/v1/debit/payment-host-to-host.
- Refund: POST /direct-debit/core/v1/debit/refund.
- Unbinding: POST /direct-debit/core/v1/registration-account-unbinding.
- Tokenization scheme; OTP/PIN is required for every payment.
- Source explicitly says full and partial refund supported for successful payment.

BJB, Sinarmas, BNC, BTN and BSS VA; i.saku and ShopeePay; BRI, CIMB and Mandiri Direct Debit remain source-discovered but not schema-extracted. Do not extrapolate provider contracts.


## Non-SNAP Online-to-Offline - Alfa Group

Source overview: https://developers.doku.com/accept-payments/direct-api/non-snap/convenience-store.md
Detailed provider guide: https://developers.doku.com/accept-payments/direct-api/non-snap/convenience-store/alfa-group.md

| Operation | Method | Path | Notes |
|---|---|---|---|
| DGPC create payment code | POST | /alfa-online-to-offline/v2/payment-code | DOKU generates code |
| MGPC register payment code | POST | /alfa-online-to-offline/v2/merchant-payment-code | Merchant supplies code |
| Update / cancel payment code | PATCH | /alfa-online-to-offline/v2/payment-code | status ACTIVE updates; DELETE cancels |
| DIPC inquiry callback | POST | Merchant-configured Inquiry URL | DOKU calls merchant at acquirer inquiry time |

Common Non-SNAP headers: Client-Id, Request-Id (max 128), Request-Timestamp (UTC ISO8601 UTC+0), Signature (HMACSHA256). Apply Digest for POST as required by the general Non-SNAP request-signature page. Verify DOKU's request signature for DIPC and sign the merchant's inquiry response.

DGPC required fields: order.invoice_number (unique max64), order.amount (IDR integer, Close Amount only, max12 digits), online_to_offline_info.reusable_status (boolean), customer.name (max64). Optional: expired_time (minutes, default60, max5 digits), info (max30), customer.email (max128), additional_info.override_notification_url.

DGPC response includes payment_code, how_to_pay_page, how_to_pay_api, created_date/expired_date (yyyyMMddHHmmss UTC+7) and created_date_utc/expired_date_utc.

MGPC required fields: same order/customer data, merchant-generated online_to_offline_info.payment_code (max20), reusable_status. Alfa O2O supports Close Amount only.

DIPC request constants:
- service.id = ONLINE_TO_OFFLINE
- acquirer.id = ALFA
- channel.id = ONLINE_TO_OFFLINE_ALFA
- online_to_offline_info.payment_code
- online_to_offline_inquiry.date (UTC ISO8601)
- online_to_offline_inquiry.identifier (optional array)

DIPC response statuses and HTTP:
- success: 200
- decline: 400
- billing_already_paid: 400
- billing_was_expired: 400
- billing_not_found: 404
- invalid_signature: 401

For DIPC, merchant must register separate Sandbox and Production Inquiry URLs with DOKU. Inquiry response is distinct from the asynchronous payment notification.

O2O overview facts:
- Alfa O2O supports Aggregator and Direct models.
- Indomaret supports Direct only.
- Payment code = BIN + unique code.
- MGPC/DIPC require DOKU-provided/confirmed BIN.
- One transaction cannot combine DGPC/MGPC/DIPC.
- O2O supports FIX BILL only.
- reusable_status true permits multiple payments; false permits one payment (overview says default false).

Indomaret overview discovery:
- channel name: indomaret-online-to-offline
- version: v2
- Direct model only
- individual request schema remains not extracted; do not copy Alfa body.

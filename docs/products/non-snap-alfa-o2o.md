# Non-SNAP Convenience Store / Online-to-Offline

Sources:
- https://developers.doku.com/accept-payments/direct-api/non-snap/convenience-store.md
- https://developers.doku.com/accept-payments/direct-api/non-snap/convenience-store/alfa-group.md
- https://developers.doku.com/accept-payments/direct-api/non-snap/convenience-store/indomaret.md

### Provider and settlement models

DOKU documents Aggregator and Direct funding models:
- Alfa O2O: Aggregator and Direct.
- Indomaret: Direct only.

The payment code contains a BIN component plus a unique payment code. For MGPC or DIPC, contact DOKU to obtain or confirm a BIN. One transaction cannot combine multiple features. O2O supports FIX BILL only.

### Three integration modes

1. DGPC (DOKU Generated Payment Code): merchant calls DOKU; DOKU creates a unique code. Suitable for e-commerce.
2. MGPC (Merchant Generated Payment Code): merchant creates the unique code and registers it with DOKU. Suitable for top-up models.
3. DIPC (Direct Inquiry): merchant owns/registers the code; DOKU sends an inquiry to the merchant's configured Inquiry URL at payment time.

Reusable status:
- true: a code can be paid more than once.
- false: a code can only be paid once.
- O2O overview says default is false when omitted. Alfa create guides mark reusable_status mandatory; send it explicitly.

### Alfa Group - DGPC

- Method: POST.
- Sandbox: https://api-sandbox.doku.com/alfa-online-to-offline/v2/payment-code
- Production: https://api.doku.com/alfa-online-to-offline/v2/payment-code
- Auth: Non-SNAP.
- Headers: Client-Id, Request-Id (unique, max 128), Request-Timestamp (UTC ISO8601 UTC+0), Signature (HMACSHA256=...), Digest where required by general POST signature contract.

Request fields:
- order.invoice_number: required string, unique per request, max 64.
- order.amount: required numeric IDR integer without decimal, max 12 digits; Alfa only supports Close Amount.
- online_to_offline_info.expired_time: optional numeric minutes, max 5 digits, default 60.
- online_to_offline_info.reusable_status: required true/false setting; the source table labels its type as number while examples use JSON boolean. Confirm accepted wire type with DOKU if validation rejects it.
- online_to_offline_info.info: optional string max 30, displayed at Alfa POS.
- customer.name: required string max 64.
- customer.email: optional string max 128.
- additional_info.override_notification_url: optional; overrides configured Notification URL.

Response fields:
- order.invoice_number.
- online_to_offline_info.payment_code (required).
- online_to_offline_info.how_to_pay_page (optional hosted instruction page).
- online_to_offline_info.how_to_pay_api (optional API for customized payment instructions).
- created_date / expired_date use yyyyMMddHHmmss in UTC+7.
- created_date_utc / expired_date_utc are UTC ISO timestamps.
- DOKU sends HTTP Non-SNAP notification to configured Notification URL after customer payment.

### Alfa Group - MGPC

- Method: POST.
- Sandbox: https://api-sandbox.doku.com/alfa-online-to-offline/v2/merchant-payment-code
- Production: https://api.doku.com/alfa-online-to-offline/v2/merchant-payment-code
- Auth: Non-SNAP.

Request fields:
- order.invoice_number: required unique string max 64.
- order.amount: required numeric IDR integer without decimal, max 12 digits; Close Amount only.
- online_to_offline_info.payment_code: required merchant-generated string max 20.
- online_to_offline_info.expired_time: optional numeric minutes, max 5 digits, default 60.
- online_to_offline_info.reusable_status: required true/false setting; source table/example type differs.
- online_to_offline_info.info: optional string max 30.
- customer.name: required string max 64.
- customer.email: optional string max 128.

### Alfa Group - DIPC

DIPC is an inbound request from DOKU to a merchant-owned Inquiry URL.

Setup:
1. Merchant generates payment code; max 20 digits.
2. Contact DOKU to register separate Sandbox and Production Inquiry URLs.
3. When customer pays at Alfa, DOKU POSTs an inquiry to merchant.

Request headers from DOKU: Client-Id, Request-Id (unique, max 128), Request-Timestamp (UTC ISO8601 UTC+0), Signature. Verify HMACSHA256 against raw request/body according to Non-SNAP contract.

Request body:
- service.id = ONLINE_TO_OFFLINE.
- acquirer.id = ALFA.
- channel.id = ONLINE_TO_OFFLINE_ALFA.
- online_to_offline_info.payment_code.
- online_to_offline_inquiry.date (ISO8601 UTC).
- online_to_offline_inquiry.identifier (optional acquiring identifiers array).

Merchant response statuses and HTTP mappings:
- success -> HTTP 200.
- decline -> HTTP 400.
- billing_already_paid -> HTTP 400.
- billing_was_expired -> HTTP 400.
- billing_not_found -> HTTP 404.
- invalid_signature -> HTTP 401.

Response headers include Client-Id, same Request-Id, Response-Timestamp (UTC ISO8601) and merchant-generated Signature. Response body includes order.invoice_number, order.amount, online_to_offline_info.payment_code, online_to_offline_inquiry.status and customer. Alfa amount is Close Amount; IDR integer max 12 digits.

This DIPC response is an inquiry decision, not the final payment notification. After payment is completed, DOKU also sends HTTP Notification.

### Alfa update / cancel payment code

- Method: PATCH.
- Sandbox: https://api-sandbox.doku.com/alfa-online-to-offline/v2/payment-code
- Production: https://api.doku.com/alfa-online-to-offline/v2/payment-code
- Auth: Non-SNAP.
- Request includes order.invoice_number, online_to_offline_info.payment_code (required), status (required: ACTIVE or DELETE), reusable_status (required). Expiry/info/customer fields can be changed when supplied.
- Amount may be updated for Close Amount and must be numeric IDR integer > 0, max 12 digits.
- Set status = DELETE to cancel a payment code.

### Indomaret

The O2O overview identifies channel name indomaret-online-to-offline, version v2 and Direct settlement model only. The individual Indomaret page could not be retrieved. The endpoint template is discoverable, but method/schema/headers are NOT transcribed as a full provider contract. Do not copy Alfa schema into Indomaret.

## Rust design notes

- Use separate types for DGPC, MGPC and DIPC rather than a bool.
- Represent payment_code and BIN as strings to preserve leading zeros.
- Do not infer payment completion from payment-code generation.
- For DIPC, implement a merchant HTTP handler that verifies DOKU request before lookup and returns a DOKU-signed inquiry response.
- For register flows, implement a separate asynchronous notification handler.
- Persist reusable_status, expiry, payment code, invoice and notification metadata.
- O2O amount is IDR integer Close Amount; do not reuse QRIS decimal-string amount models.

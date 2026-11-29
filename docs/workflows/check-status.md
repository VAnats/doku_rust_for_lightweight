# DOKU Check Status and reconciliation

Check Status is a reconciliation operation, not a replacement for notifications and not proof that every product has the same request or response schema. Use the provider-specific branch below and the exact current operation page.

## Timing and safe use

The SNAP Check Status guide warns to call Check Status after 60 seconds after payment completion. Treat this as a documented minimum timing instruction for that guide, not as a universal polling interval for every DOKU product.

A payment-create timeout is ambiguous. Do not create a new payment or blindly retry a financial request because the client timed out. Reconcile using the original merchant reference, provider reference, notification inbox and the supported Check Status API. Preserve all identifiers from the original request.

## Non-SNAP (Checkout and Direct API channels)

- Method: `GET`
- Path: `/orders/v1/status/{order.invoice_number_or_request_id}`
- Host: Sandbox `https://api-sandbox.doku.com`; production `https://api.doku.com`
- Identifier: the `order.invoice_number` or original `Request-Id` used when creating the payment.
- Protocol: Non-SNAP HMAC-SHA256. GET requests do not include a Digest. Sign Client-Id, Request-Id, Request-Timestamp and the exact Request-Target, one component per line.
- Timestamp: the Non-SNAP Check Status page specifies UTC ISO 8601 UTC+0.
- No request body is documented.

The guide's channel-level status mapping contains `PENDING`, `SUCCESS`, `FAILED`, `EXPIRED`, `REFUNDED`, `TIMEOUT` and `REDIRECT`. Applicability and finality differ by channel. In particular, the table does not mark `FAILED` as final and says the meaning/action is channel-specific. Do not collapse these values into a universal state machine.

The response is similar to HTTP Notification and may omit fields in certain status cases. The official page includes separate provider examples; model the relevant channel, not a single strict response schema.

## SNAP Virtual Account

- Method: `POST`
- Path: `/orders/v1.0/transfer-va/status`
- Host: `https://api-sandbox.doku.com` or `https://api.doku.com`
- Protocol: SNAP symmetric signature with B2B access token.
- Request body required by the common section: `partnerServiceId`, `customerNo`, `virtualAccountNo`.
- `inquiryRequestId` is conditional; omitting it can return an array of transactions for the VA number.
- `paymentRequestId` is optional in the request and becomes relevant when payment has happened.
- Response examples vary by bank and status; the guide explicitly says some parameters may be absent in certain status cases. Do not model a single strict response DTO from one bank example.

Keep `partnerServiceId` left-padding and VA concatenation behavior exactly as documented for the relevant bank. Avoid normalizing significant leading spaces or zeroes.

## SNAP Direct Debit and E-Wallet

The guide documents:

- Method: `POST`
- Path: `/orders/v1.0/debit/status`
- Host: Sandbox `https://api-sandbox.doku.com`; production `https://api.doku.com`
- Protocol: SNAP symmetric signature with B2B access token.
- `serviceCode` is mandatory and is documented as `55` for this Check Status API.
- The request can correlate by `originalPartnerReferenceNo`, `originalReferenceNo`, and/or `originalExternalId`; other fields such as `transactionDate`, `amount`, `merchantId`, `subMerchantId`, `externalStoreId` and `additionalInfo` are optional in the shared request table.

The Check Status guide's response table lists `latestTransactionStatus` values: `00` success, `01` initiated, `02` paying, `03` pending, `04` refunded, `05` canceled, `06` failed and `07` not found. This mapping is sourced from the Direct Debit/E-Wallet response sections; verify the provider-specific page before treating it as universal for other products.

The response body is described as similar to the notification. The page warns that fields may be omitted for some status cases and points to the Postman Collection for testing. Treat provider, status and operation variants as part of the response schema.

## State-machine guidance

- `00`: payment success only where the selected product's source maps this value to success.
- `01`, `02`, `03`: non-terminal states; do not fulfil.
- `04`: refunded; do not reinterpret as a new payment success.
- `05`: canceled; do not fulfil.
- `06`: failed; apply the product-specific rules.
- `07`: not found; check reference correctness and source-specific semantics before creating a replacement transaction.

Keep payment state separate from refund state. A Check Status HTTP 200 or API-level successful response means the query was processed; it does not itself mean the underlying payment succeeded. Evaluate the transaction status field.

## Kirim DOKU bank transfer status

- Method: `POST`
- Path: `/snap/v1.1/qr/qr-mpm-status`
- Host: Sandbox `https://api-sandbox.doku.com`; production `https://api.doku.com`
- Protocol: SNAP symmetric HMAC-SHA512 with the access token.
- Headers: `X-EXTERNAL-ID`, `X-PARTNER-ID`, `X-SIGNATURE`, `X-TIMESTAMP`, `CHANNEL-ID`.
- Visible request fields: `originalPartnerReferenceNo` (required), `originalReferenceNo` (optional), `originalExternalId` (optional), `serviceCode` (required).
- Response status values: `00` Success, `03` Pending, `04` Refunded, `06` Failed.

**Blocked:** the published OpenAPI required array also lists `beneficiaryAccountNumber` and `beneficiaryBankCode`, but those properties are missing from the visible request schema. Keep `payout.kirim_doku.check_status` at `NEEDS_CONFIRMATION` until DOKU confirms the body shape. See SRC-006.

## Official sources

- Non-SNAP Check Status: https://developers.doku.com/get-started-with-doku-api/check-status-api/non-snap.md
- SNAP Check Status: https://developers.doku.com/get-started-with-doku-api/check-status-api/snap.md
- Kirim DOKU Check Status: https://developers.doku.com/payout/kirim-doku/check-status.md
- Non-SNAP GET signing: https://developers.doku.com/get-started-with-doku-api/signature-component/non-snap/signature-from-api-get-method.md

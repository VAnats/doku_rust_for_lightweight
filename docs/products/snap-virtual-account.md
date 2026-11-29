# SNAP Virtual Account - bank operation reference

Primary index: https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account.md

## Integration modes

The provider guides describe two approaches.

**Create VA**
- DGPC (DOKU Generated Payment Code): DOKU generates the VA number; suitable for e-commerce.
- MGPC (Merchant Generated Payment Code): merchant generates the VA number; suitable for top-up models.
The VA is registered with DOKU, and the acquirer inquires against DOKU when the customer pays.

**Direct Inquiry (DIPC)**
The merchant owns/registers the VA number. DOKU forwards an acquirer inquiry to the merchant's configured Inquiry URL. The merchant must coordinate and register separate Sandbox and Production Inquiry URLs with DOKU. The BCA guide states merchant-generated payment codes are at most 23 digits.

Do not confuse Direct Inquiry (inbound inquiry from DOKU) with an outbound status inquiry.

## Confirmed Create VA endpoint

The following current bank-specific pages explicitly show the same create path and service code: BCA, BRI, Mandiri, BNI, Permata, CIMB and BSI.

| Property | Value |
|---|---|
| Method | POST |
| Path | /virtual-accounts/bi-snap-va/v1.1/transfer-va/create-va |
| Service code | 27 |
| Sandbox | https://api-sandbox.doku.com |
| Production | https://api.doku.com |
| Auth | SNAP B2B bearer access token |
| Signature | SNAP symmetric HMAC-SHA512 in these bank guides |
| CHANNEL-ID | H2H |
| Headers | X-TIMESTAMP, X-SIGNATURE, X-PARTNER-ID, X-EXTERNAL-ID, CHANNEL-ID, Authorization |

Timestamp formatting is endpoint-specific. For example, the BCA page states merchant local time and shows the pattern yyyy-MM-ddTHH:mm:ssZ, while QRIS shows a zone-offset pattern. Do not assume these formats are interchangeable; preserve the exact contract/sample for the selected bank and confirm ambiguous serialization.

Official sources:
- BCA: https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/bca-virtual-account.md
- BRI: https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/bri-virtual-account.md
- Mandiri: https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/mandiri-virtual-account.md
- BNI: https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/bni-virtual-account.md
- Permata: https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/permata-virtual-account.md
- CIMB: https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/cimb-virtual-account.md
- BSI: https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/bsi-virtual-account.md

Other indexed providers whose full operation contracts were not extracted in this review: BJB, Bank Sinarmas, BNC, BTN and BSS. Do not assume their exact operation set or schema until their own pages are inspected.

## BCA-specific operation set

The BCA page explicitly lists:
- Create VA DGPC or MGPC: POST /virtual-accounts/bi-snap-va/v1.1/transfer-va/create-va, service code 27.
- Direct Inquiry: POST /virtual-accounts/bi-snap-va/v1.1/transfer-va/inquiry, service code 24.
- Payment Notification: inbound POST at /v1.1/transfer-va/payment in the example OpenAPI.
- Delete VA: DELETE /virtual-accounts/bi-snap-va/v1.1/transfer-va/delete-va.
- Update VA: PUT /virtual-accounts/bi-snap-va/v1.1/transfer-va/update-va.
- Check Status: use the separate SNAP Check Status API when notifications are missing or ambiguous.

Only the BCA guide was checked for delete/update and DIPC in detail. Do not apply these operations to another bank without checking its page.

## Confirmed BCA schema semantics

These field descriptions come from the BCA schema and may be bank-specific. Compare the chosen bank's OpenAPI schema before reuse.

| Field | Meaning / constraints |
|---|---|
| partnerServiceId | Company code/BIN-like identifier; string up to 8 chars; BCA example left-pads with spaces |
| customerNo | Unique customer number, string up to 20 digits |
| virtualAccountNo | Composite VA identifier; up to 28 chars; source describes partnerServiceId + customerNo |
| virtualAccountName | Customer name, string 1-255 |
| virtualAccountEmail | Customer email, string 1-255 |
| virtualAccountPhone | Customer phone; example format 62xxxxxxxxx; string 9-30 |
| totalAmount.value | String with 2 decimal places; max 16.2 |
| totalAmount.currency | Currency string, max 3; IDR in examples |
| virtualAccountTrxType | C = Closed Amount, O = Open Amount, V = Bill Variable Amount |
| expiredDate | Expiry timestamp; exact timezone is schema-specific |
| inquiryRequestId | Unique inquiry request ID, string up to 30 |
| trxId | Merchant invoice/reference in BCA DIPC response; up to 32 |
| virtualAccountConfig.minAmount/maxAmount | Optional two-decimal strings for O/V amount range |

### BCA payment notification payload

The BCA notification schema requires partnerServiceId, customerNo, virtualAccountNo, virtualAccountName, trxId, paidAmount and additionalInfo.

Its response schema includes responseCode, responseMessage and virtualAccountData. The virtualAccountData includes paymentRequestId and paidAmount. The source says paymentRequestId is a unique identifier generated by the PJP; when payment comes from Direct Inquiry, it must match inquiryRequestId.

### BCA open amount and variable amount

- Open Amount (type O): send totalAmount.value = 0 and currency IDR. Customer enters the amount at payment time.
- Bill Variable Amount (type V): send the bill amount; the customer can choose a payment amount according to the enabled model.
- Optional virtualAccountConfig.minAmount and maxAmount are supported for O/V.

These features and field semantics are extracted from the BCA guide only.

## Lifecycle

1. Obtain SNAP B2B access token.
2. Create the VA using the selected bank's DGPC/MGPC endpoint and schema.
3. Present virtualAccountData.virtualAccountNo returned by DOKU.
4. Receive payment notification at the configured URL.
5. Verify signature using raw body and documented SNAP notification rules.
6. Validate bank, amount, currency, VA number, invoice and status.
7. If notification is missing, use SNAP Check Status API.
8. For DIPC, register Inquiry URL with DOKU and respond using the provider's request/response contract.
9. Delete/update VA only where the bank guide supports it.

## Rust model guidance

Preserve bank-specific differences. Avoid one universal VirtualAccountRequest unless the bank differences remain explicit through tagged variants or feature structs. Keep numeric-looking IDs as strings. Keep money as decimal strings where DOKU schemas require strings.

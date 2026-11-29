# DOKU field and protocol glossary

A term can have different constraints between products. The exact operation schema overrides this glossary.

## Common identifiers and headers

| Field/header | Common meaning | Caution |
|---|---|---|
| Client-Id / X-CLIENT-KEY | Merchant/client identifier | Header name varies by protocol |
| Secret Key / clientSecret | Merchant secret material | Never log or commit |
| Request-Id | Non-SNAP request identifier | Follow exact format/uniqueness rule |
| Request-Timestamp | Non-SNAP signed request timestamp | UTC/offset is operation-specific |
| Request-Target | Non-SNAP path in canonical signature | Do not substitute full origin |
| Digest | Base64 SHA-256 body for documented Non-SNAP POST | Use exact raw bytes |
| X-PARTNER-ID | SNAP partner/merchant identifier | Not every merchant/business identifier |
| X-EXTERNAL-ID | SNAP external request reference | Some endpoints require numeric daily-unique string |
| X-TIMESTAMP | SNAP signed timestamp | Timezone rule is operation-specific |
| X-SIGNATURE | SNAP signature | Could be symmetric or asymmetric |
| CHANNEL-ID | Channel routing identifier | Values such as H2H are product/merchant-specific |
| Authorization | B2B bearer token | Canonical signature uses raw token without Bearer prefix only where specified |
| Authorization-Customer | Customer/B2B2C token in selected flows | Separate from B2B token |
| partnerReferenceNo | Merchant-side transaction reference | Used for matching/reconciliation; constraints vary |
| referenceNo | DOKU-side transaction reference | Preserve returned value |
| originalReferenceNo | Original DOKU reference for follow-up operation | Not equivalent to partner reference |
| originalPartnerReferenceNo | Merchant reference of original transaction | Must match original payment |
| partnerRefundNo | Merchant refund reference | Follow refund-specific unique rules |

## SNAP Virtual Account

| Term | Meaning |
|---|---|
| DGPC | DOKU Generated Payment Code |
| MGPC | Merchant Generated Payment Code |
| DIPC | Direct Inquiry; DOKU forwards bank inquiry to merchant Inquiry URL |
| partnerServiceId | Company code/BIN-like identifier; BCA schema shows left padding with spaces |
| customerNo | Customer number component, up to 20 digits in BCA schema |
| virtualAccountNo | VA number, often derived from partnerServiceId + customerNo |
| virtualAccountTrxType | BCA schema values: C = Closed Amount, O = Open Amount, V = Bill Variable Amount |
| inquiryRequestId | Unique inquiry request identifier |
| paymentRequestId | PJP-generated unique identifier; for DIPC payment it matches inquiryRequestId |
| trxId | Merchant invoice/reference in BCA DIPC response |
| paidAmount / totalAmount | Amount object with string value and currency in BCA schema |

## QRIS

| Term | Meaning |
|---|---|
| qrContent | Encoded QRIS content; preserve exactly |
| merchantId | DOKU-issued merchant identifier after QRIS registration approval |
| terminalId | Merchant terminal identifier |
| feeType | QRIS fee type; documented enum 1 is No Tips |
| validityPeriod | ISO 8601 expiry |
| serviceCode | Operation-specific value; QRIS query guide documents 47 |

## E-Wallet / Direct Debit

| Term | Meaning |
|---|---|
| Account Binding / Tokenization | Customer authorizes account/token relationship |
| B2B token | Merchant/service access token |
| Customer token / B2B2C token | Customer-context token; not interchangeable with B2B |
| paymentType SALE | OVO one-time payment mode in current guide |
| paymentType RECURRING | OVO scheduled recurring payment mode in current guide |
| webRedirectUrl | Customer redirect URL in interactive payment |
| validUpTo | Payment URL expiry when present in provider schema |

## Payment and financial lifecycle

| Concept | Meaning |
|---|---|
| Payment status | State of a payment transaction |
| Refund status | State of a refund operation; independent of payment |
| Settlement status | Whether and when funds settled to merchant |
| Payout status | State of merchant-initiated money-out |
| Notification | Asynchronous server-to-server event |
| Check Status | Merchant-initiated reconciliation API |
| Idempotency | Prevents duplicate logical operations on retries |
| Merchant activation | DOKU-side product/channel enablement; public listing is not entitlement |

## Rust type guidance

- Preserve IDs/codes as strings, including leading zeroes and padding spaces.
- Preserve amount as string if DOKU schema says string; don't globally convert to f64.
- Use decimal-safe types or integer minor units internally, then serialize exactly as required.
- Use explicit offset-aware timestamps.
- Use enums only when source defines a closed enum; otherwise preserve unknown future values.

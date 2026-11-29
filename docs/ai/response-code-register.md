# DOKU response and error-code handling

Error codes are product/endpoint scoped. This register records a few currently inspected examples, not a universal DOKU error taxonomy. Use the exact product table before choosing an application action.

## Common handling principles

1. Preserve HTTP status and DOKU body response code separately.
2. Parse provider response code as a string; do not assume it is an integer.
3. Log request correlation IDs and a redacted response body.
4. Distinguish transport timeout, HTTP failure and business-level decline.
5. For a payment/refund/payout timeout, mark the result ambiguous and reconcile before retrying.
6. Do not retry validation errors, permission errors or terminal business declines without correcting the request.
7. Treat rate limiting (429) according to the endpoint's documented policy and bounded backoff; do not infer an undocumented retry window.
8. A 2xx API response can still represent a pending transaction. Read the operation's business status.

## SNAP response-code page examples

The published HTTP Status and Case Code page contains these recurring examples in its product tables:

| HTTP family | Case code | Meaning shown by source | Safe default |
|---|---:|---|---|
| 400 | 00 | Bad Request / parsing failure | Fix request; do not retry unchanged |
| 400 | 01 | Invalid field format | Fix named field |
| 400 | 02 | Invalid/missing mandatory field | Fix request schema |
| 401 | 00 | Unauthorized; includes signature/client/auth causes | Verify credentials, signature and access |
| 401 | 01 | Invalid B2B token in applicable SNAP tables | Refresh token only after checking token handling |
| 429 | 00 | Too Many Requests | Bounded backoff only if the operation is safe/idempotent |
| 500 | 00/01/02 | General/internal/external error in some product tables | Treat financial outcome as potentially ambiguous; reconcile |
| 504 | 00 | Timeout in some product tables | Reconcile original reference before any retry |

The same page contains endpoint/product-specific case codes for VA, QRIS and Kirim DOKU. Do not merge them into one global response-code enum.

## Kirim DOKU examples

The page lists examples such as duplicate `X-EXTERNAL-ID` as a 409 conflict and a duplicate processed `partnerReferenceNo` as a distinct conflict for certain transfer operations. It also documents a pending outcome for some 202/500/504 cases. Keep the operation-specific distinction; a transport or HTTP 5xx result is not automatically a final failed payout.

## Required catalogue fields

For each extracted operation, capture:

- HTTP status;
- DOKU response/case code;
- message and field placeholder;
- transaction status, if present;
- whether the source classifies the result as success, pending or failed;
- whether retry is safe, unsafe, or requires reconciliation;
- exact source URL and checked date.

## Official source

https://developers.doku.com/get-started-with-doku-api/response-code/http-status-and-case-code

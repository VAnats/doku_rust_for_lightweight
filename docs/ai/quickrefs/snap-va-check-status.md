# SNAP Virtual Account Check Status — quick reference

**Method/path:** `POST /orders/v1.0/transfer-va/status`

**Hosts:** Sandbox `https://api-sandbox.doku.com`; production `https://api.doku.com`.

**Protocol/headers:** SNAP symmetric HMAC-SHA512 with B2B access token. Headers documented: `X-TIMESTAMP`, `X-SIGNATURE`, `X-PARTNER-ID`, `X-EXTERNAL-ID`, `Authorization: Bearer <token>`, `Content-Type: application/json`.

**Required body:** `partnerServiceId`, `customerNo`, `virtualAccountNo`. `inquiryRequestId` is conditional; if omitted, the response may contain an array of transactions for that VA. `paymentRequestId` is optional in the request and becomes relevant/required in the response after payment.

**Identifier handling:** preserve partnerServiceId padding, leading spaces/zeroes and provider-specific concatenation rules.

**Response:** similar to notification; bank/status branches can omit fields. Do not generate one strict DTO for every bank.

**Timing:** the SNAP Check Status guide says to call after 60 seconds after payment completion.

**Source:** https://developers.doku.com/get-started-with-doku-api/check-status-api/snap.md

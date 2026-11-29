# SNAP Direct Debit / E-Wallet Check Status — quick reference

**Method/path:** `POST /orders/v1.0/debit/status`

**Hosts:** Sandbox `https://api-sandbox.doku.com`; production `https://api.doku.com`.

**Protocol/headers:** SNAP symmetric HMAC-SHA512 with B2B access token. Headers include `X-TIMESTAMP`, `X-SIGNATURE`, `X-PARTNER-ID`, `X-EXTERNAL-ID`, `Authorization: Bearer <token>`, `Content-Type: application/json`.

**Service code:** `serviceCode = "55"` in the shared Check Status guide.

**Correlation:** use original `originalPartnerReferenceNo`, `originalReferenceNo`, and/or `originalExternalId`. Other request properties are optional according to the shared table; consult the provider-specific guide.

**Status values:** `00` Success, `01` Initiated, `02` Paying, `03` Pending, `04` Refunded, `05` Canceled, `06` Failed, `07` Not Found.

**Response:** similar to provider notification and may omit fields by status. The status code table is not a universal enum for products outside this SNAP family.

**Source:** https://developers.doku.com/get-started-with-doku-api/check-status-api/snap.md

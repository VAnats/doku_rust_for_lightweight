# Kirim DOKU Check Status — quick reference (request blocked)

**Method/path:** `POST /snap/v1.1/qr/qr-mpm-status`

**Hosts:** Sandbox `https://api-sandbox.doku.com`; production `https://api.doku.com`.

**Documented headers:** `X-EXTERNAL-ID` (numeric, unique per day), `X-PARTNER-ID`, `X-SIGNATURE`, `X-TIMESTAMP` (local time with offset), `CHANNEL-ID` (example `H2H`). The page's visible header list does not show Authorization; do not add undocumented headers.

**Visible body schema:** `originalPartnerReferenceNo` (required, max64), `originalReferenceNo` (optional, max64), `originalExternalId` (optional, max32), `serviceCode` (required, max2; original transaction's service code; example `43`).

**Blocking conflict SRC-006:** the OpenAPI required array also lists `beneficiaryAccountNumber` and `beneficiaryBankCode`, but those properties do not appear in the visible request schema. The example body omits them. Keep this operation at `NEEDS_CONFIRMATION / partial_blocked`; do not generate a request until DOKU confirms the current schema.

**Response status:** `00` Success, `03` Pending, `04` Refunded, `06` Failed. HTTP 200 only indicates the status query was processed.

**Protocol:** page describes SNAP symmetric HMAC-SHA512 using an access token in the canonical string. Confirm complete access-token/header semantics from current merchant-specific docs before implementation.

**Source:** https://developers.doku.com/payout/kirim-doku/check-status.md

# Kirim DOKU Refund Notification — quick reference

**Direction:** DOKU calls the merchant-hosted callback. **Method/path:** `POST /{merchantUrlRefundNotification}`.

**Headers:** `requestId`, `agentKey`, `signature`, `Content-Type: application/json`.

**Required payload:** `transactionId` (max16), `activityCode`, `message`, `processDate`.

**Acknowledgement:** HTTP 200 JSON with `status`, `transactionId`, `responseCode`, `responseMessage`. Response code `00` = processed, `01` = duplicate/already processed, other values = failure.

**Retry:** maximum three callback attempts or until response is accepted. The page gives no retry intervals; do not copy generic notification retry intervals. The Sandbox test note requires a trigger transfer using beneficiaryAccountNumber `7746555134`.

**Critical signature gap:** `signature` is described as a partner-generated authorization code validated by Kirim DOKU; the callback page does not publish a canonical string or algorithm. Do not reuse Non-SNAP/SNAP HMAC by analogy.

**Source:** https://developers.doku.com/payout/kirim-doku/refund-notification.md

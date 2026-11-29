# Kirim DOKU Unpaid Notification — quick reference

**Direction:** DOKU calls the merchant-hosted callback. **Method/path:** `POST /{merchantUrlUnpaidNotification}`.

**Headers:** `requestId`, `agentKey`, `signature`, `Content-Type: application/json`.

**Required payload:** `transactionId` (max16), `invoiceNumber`, `transactionStatus`, `activityCode`, `message`, `processDate`, `createdTime`. Optional: `sendTrxId` (max64). `createdTime` is epoch milliseconds represented as a string.

**transactionStatus:** `50` Success, `35` Failed, `20` Unpaid, `40` Refunded.

**Acknowledgement:** HTTP 200 JSON with `status`, `transactionId`, `responseCode`, `responseMessage`. Response code `00` = processed, `01` = duplicate/already processed, other values = failure.

**Retry:** the page does not specify delivery count or intervals for this callback. Transaction Info API is documented as an alternative. Sandbox timing and trigger-bank/account rules are documented in the full guide.

**Critical signature gap:** `signature` is described as a partner-generated authorization code validated by Kirim DOKU; the callback page does not publish a canonical string or algorithm. Do not reuse Non-SNAP/SNAP HMAC by analogy.

**Source:** https://developers.doku.com/payout/kirim-doku/unpaid-notification.md

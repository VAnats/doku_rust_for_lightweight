# SNAP QRIS — quick reference

**Protocol:** SNAP symmetric HMAC-SHA512 with B2B access token. Canonical string is method:path:raw-token:lowercase-hex-SHA256(minified JSON):timestamp. Use exact request body bytes and endpoint path.

**Common B2B headers:** X-PARTNER-ID, X-EXTERNAL-ID (numeric and unique same day), X-TIMESTAMP (current QRIS guide says local time with zone offset), X-SIGNATURE, Authorization: Bearer B2B token, CHANNEL-ID: H2H.

**Amounts:** QRIS amount fields are decimal strings such as \`15000.00\`, not Checkout integer amounts. Preserve them as strings.

**Operation IDs:** \`snap.qris.generate\`, \`snap.qris.query\`, \`snap.qris.refund\`, \`snap.qris.decode\`, \`snap.qris.payment\`, \`snap.qris.cancel\`. Load only the selected operation record.

**Critical constraints:** merchantId is a DOKU-issued QRIS credential; terminalId and postalCode have source-defined constraints; refund requires issuer support and approvalCode; qrContent must be preserved exactly. B2B2C Payment schema is NEEDS_CONFIRMATION (see source-inconsistencies.md).

**Sources:** https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/qris.md
**Simulator:** https://sandbox.doku.com/qris-simulator/

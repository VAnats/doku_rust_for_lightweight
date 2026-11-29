# Authentication and signatures

This page is retained as a navigation entry. The complete AI-facing protocol guide is [docs/ai/protocol-selection.md](ai/protocol-selection.md).

DOKU has multiple signature families that must not be merged:
- Non-SNAP request and response: HMAC-SHA256.
- SNAP B2B token: RSA SHA256withRSA over client ID and X-TIMESTAMP.
- SNAP symmetric transaction: HMAC-SHA512 with access token in the canonical string.
- SNAP asymmetric transaction: RSA transaction signature with a different canonical string and no access-token component.
- MCP Server: separate MCP API key/auth model.
- Other platform products can have dedicated auth.

Read the exact operation page before coding. Official pages:
- https://developers.doku.com/get-started-with-doku-api/signature-component/non-snap/signature-component-from-request-header.md
- https://developers.doku.com/get-started-with-doku-api/signature-component/non-snap/signature-componen-from-response-header.md
- https://developers.doku.com/get-started-with-doku-api/signature-component/snap/symmetric-signature.md
- https://developers.doku.com/get-started-with-doku-api/signature-component/snap/asymmetric-signature.md
- https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/get-token-api/b2b.md

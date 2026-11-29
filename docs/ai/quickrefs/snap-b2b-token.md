# SNAP B2B access token — quick reference

**Operation:** POST \`/authorization/v1/access-token/b2b\`.
**Service code:** 73.
**Environments:** \`https://api-sandbox.doku.com\`, \`https://api.doku.com\`.

**Protocol:** SHA256withRSA / RSA PKCS#1 v1.5 signature using the merchant RSA private key. Canonical message:

\`\`\`text
client_ID|X-TIMESTAMP
\`\`\`

**Headers:** X-SIGNATURE, X-TIMESTAMP, X-CLIENT-KEY, Content-Type: application/json.

**Body:**
\`\`\`json
{"grantType":"client_credentials"}
\`\`\`

Response includes responseCode, responseMessage, accessToken, tokenType and expiresIn. Keep token in secret storage/cache; do not log or commit it.

**Blocking ambiguity:** current guide prose says X-TIMESTAMP is UTC ISO8601 UTC+0, while its request example shows +07:00. Do not choose one silently for Production; see SRC-001 in source-inconsistencies.md.

**Source:** https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/get-token-api/b2b.md

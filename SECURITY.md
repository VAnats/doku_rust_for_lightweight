# Security policy

## Reporting

Do not publish credentials, tokens, private keys, raw card data or exploitable vulnerability details in issues. For a security-sensitive report, contact the repository maintainer privately through GitHub's supported private vulnerability reporting channel.

## Credential handling

- Never commit Client IDs paired with Secret Keys, MCP API Keys, RSA private keys, SNAP access tokens or production payloads.
- Use environment variables or a secret manager.
- Keep Sandbox and Production credential sets separate.
- Restrict access to RSA private keys and use supported key formats.
- Redact authorization/signature headers and sensitive response fields from logs.
- Rotate any credential that was exposed.

## Payment and webhook safety

- Require HTTPS for merchant notification endpoints.
- Verify signatures against raw bytes and the correct protocol.
- Check timestamp freshness and maintain replay/idempotency controls.
- Validate amount, currency, merchant, invoice and channel before fulfilling an order.
- Do not use front-end redirects as proof of payment.
- Treat retries and timeouts as potentially ambiguous; reconcile transaction status before issuing another charge.
- Keep refunds and payouts behind authorization and audit controls.

## Scope

This codebase is an unofficial integration client. It is not a PCI DSS-compliant card data environment and does not authorize the application to collect or store cardholder data. Follow DOKU's and the acquirer's PCI scope rules.

# DOKU protocol selection and comparison

Select protocol using the exact operation page, not the broad product label.

## Protocol matrix

| Family | Typical use | Signing/authentication | Critical distinction |
|---|---|---|---|
| Non-SNAP | Checkout and several older/direct provider APIs | HMAC-SHA256; Base64 SHA-256 body digest for POST | Canonical request-header components |
| SNAP B2B token | Obtain SNAP access token | RSA SHA256withRSA over client ID + "|" + X-TIMESTAMP | Token endpoint asymmetric signature |
| SNAP symmetric transaction | Many SNAP B2B calls | HMAC-SHA512 over method:path:access-token:body-hash:timestamp | Access token is in canonical string |
| SNAP asymmetric transaction | Selected SNAP signature mode | RSA signature over method:path:body-hash:timestamp | No access token component in this canonical string |
| Legacy provider-specific | Older channel integrations | Exact legacy contract | Do not force it into current SNAP |
| DOKU MCP Server | AI tool access | MCP API Key and required MCP headers | Separate from REST credentials |
| Product-specific platform APIs | Refund Service, payout, wallet, partner, billing | Dedicated guide decides | May have separate credentials and auth |

## Non-SNAP request signature

Source:
https://developers.doku.com/get-started-with-doku-api/signature-component/non-snap/signature-component-from-request-header.md

For POST, components in canonical order:
1. Client-Id
2. Request-Id
3. Request-Timestamp
4. Request-Target
5. Digest

Digest is Base64(SHA-256(raw JSON body bytes)) and applies to POST. Arrange Name:Value components one per line without a trailing newline, HMAC-SHA256 with merchant Secret Key, Base64-encode and prefix HMACSHA256=.

Request-Target is the exact URL path. For DOKU-to-merchant notification, it is the merchant notification URL path. For GET, consult the Non-SNAP GET signature page; do not add POST Digest automatically.

## Non-SNAP response signature

Source:
https://developers.doku.com/get-started-with-doku-api/signature-component/non-snap/signature-componen-from-response-header.md

Components include Client-Id, Request-Id, Response-Timestamp, Request-Target and Digest for POST response. Use exact response body bytes for digest. Verify the response Signature with HMAC-SHA256 and merchant Secret Key. Response timestamp comes from response header.

A robust HTTP adapter retains request metadata, response headers and raw response bytes until response signature verification has finished.

## SNAP B2B token signature

Source:
https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/get-token-api/b2b.md

Endpoint: POST /authorization/v1/access-token/b2b. Service code shown in the page: 73.

Canonical message: client_ID + "|" + X-TIMESTAMP.

Sign using merchant RSA private key with SHA256withRSA / RSA PKCS#1 v1.5 as the asymmetric signature guide specifies. Token headers include X-SIGNATURE, X-TIMESTAMP, X-CLIENT-KEY and Content-Type application/json. The B2B page prose says UTC ISO8601 UTC+0 while a sample header shows +07:00. Treat the current operation contract and DOKU confirmation as authoritative if prose and example conflict.

## SNAP symmetric transaction signature

Source:
https://developers.doku.com/get-started-with-doku-api/signature-component/snap/symmetric-signature.md

Canonical message:
HTTPMethod + ":" + EndpointUrl + ":" + AccessToken + ":" + Lowercase(HexEncode(SHA256(minify(RequestBody)))) + ":" + TimeStamp

AccessToken is the raw token without the Bearer prefix. Minify JSON before SHA-256. The digest is lowercase hexadecimal. HMAC-SHA512 with clientSecret is Base64-encoded for X-SIGNATURE.

The QRIS guide specifies X-TIMESTAMP as merchant local time with offset. Do not hard-code UTC+07:00 for every product; follow the exact channel contract and configured merchant timezone.

## SNAP asymmetric transaction signature

Source:
https://developers.doku.com/get-started-with-doku-api/signature-component/snap/asymmetric-signature.md

Canonical message:
HTTPMethod + ":" + EndpointUrl + ":" + Lowercase(HexEncode(SHA256(minify(RequestBody)))) + ":" + TimeStamp

This differs from the symmetric transaction string: no AccessToken component. Sign with the RSA private key and exact algorithm required by the official guide. Do not use HMAC-SHA512 on an endpoint that specifies this asymmetric mode.

The official guide describes RSA key generation, public key registration and passphrase-protected PKCS#8 private key. Check the current guide for encrypted key format and passphrase handling.

## MCP credentials

DOKU MCP Server uses a separate API-key and header contract. The REST API Client ID, Secret Key, SNAP token and MCP key are not interchangeable.

Source: https://developers.doku.com/accept-payments/doku-mcp-server.md

## Conflicts and ambiguity

Prefer the operation/channel page over a generic overview. Compare sample, schema and signature guide. If prose and example disagree, record the inconsistency and ask DOKU before production. Never silently choose a value just because it makes existing code pass.

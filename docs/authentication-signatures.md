# Authentication and signature algorithms

DOKU documents multiple security schemes. Do not reuse a signature from one API family for another.

## Credentials and environments

- The merchant Client ID and Secret Key are issued through DOKU Dashboard.
- SNAP B2B also requires a merchant RSA private key and corresponding public key registration/activation with DOKU.
- Sandbox host: https://api-sandbox.doku.com
- Production host: https://api.doku.com

Keep environment credentials separate. Do not use a Sandbox Client ID with Production or vice versa.

## Non-SNAP request signature

The request metadata uses Client-Id, Request-Id, Request-Timestamp, Request-Target, Digest for POST body requests, and Signature.

The body digest is Base64(SHA-256(exact request body bytes)). The canonical message contains one component per line, in this exact order:

~~~text
Client-Id:{client-id}
Request-Id:{request-id}
Request-Timestamp:{request-timestamp}
Request-Target:{request-target}
Digest:{base64-sha256-body}
~~~

The final line is omitted when no Digest component is required. Calculate HMAC-SHA256 using the merchant Secret Key, Base64-encode the result, and prefix it with HMACSHA256=.

The request target is the endpoint path, not the full origin URL. Preserve the exact path and query string sent to DOKU. Do not add an extra newline at the end of the canonical message.

Rust helper: signature::sign_non_snap.

## SNAP B2B token signature

DOKU's B2B token endpoint is:

~~~http
POST /authorization/v1/access-token/b2b
~~~

The documented request body is:

~~~json
{"grantType":"client_credentials"}
~~~

The request headers include X-SIGNATURE, X-TIMESTAMP, and X-CLIENT-KEY. The signature message is:

~~~text
{client_id}|{timestamp}
~~~

Sign that message using SHA256withRSA (RSA PKCS#1 v1.5) with the merchant private key; Base64-encode the signature. The private key can be stored as PKCS#8 PEM or PKCS#1 PEM in this crate.

Rust helper and HTTP operation:
- signature::sign_snap_b2b_token
- DokuClient::snap_get_b2b_token

## SNAP transactional signature

For SNAP transactions, DOKU documents HMAC-SHA512 with the merchant Client Secret. First minify the JSON body, calculate SHA-256, and encode the digest as lowercase hexadecimal. Then build:

~~~text
HTTP_METHOD:ENDPOINT_PATH:ACCESS_TOKEN:LOWERCASE_HEX_SHA256_BODY:TIMESTAMP
~~~

The access token is the raw token value (without the Bearer prefix) inside the string-to-sign. Use the same compact request body bytes for signing and for the outgoing request. For requests without a body, follow the empty-body rule specified for that endpoint. DOKU SNAP transactional channel examples use the merchant-local timestamp with an explicit UTC+07:00 offset. This crate formats transaction headers and the corresponding signature timestamp as +07:00; the separate B2B token endpoint uses UTC (Z).

The resulting HMAC-SHA512 is Base64-encoded and sent in X-SIGNATURE. Transactional headers commonly include Authorization: Bearer {token}, X-PARTNER-ID, X-EXTERNAL-ID, X-TIMESTAMP, and where required CHANNEL-ID.

Rust helper: signature::sign_snap.

## Signature verification

Use DOKU's documented canonical components and the raw received request bytes. For incoming Non-SNAP notifications, verify the Signature with the matching request headers and merchant Secret Key. For SNAP callbacks, confirm the specific product's notification signature requirements before applying the SNAP transaction verifier.

The crate uses the HMAC crate's constant-time verification function for comparison. A correct signature alone is not enough: validate timestamp age, unique request/event ID, amount, currency, order reference, merchant identity, channel and legal state transition.

## DOKU MCP Server authentication is separate

The DOKU MCP Server has its own MCP API Key and authorization contract. It is not the same thing as this REST SDK's Client ID/Secret Key, SNAP RSA key, or transaction access token. See [MCP Server](mcp-server.md).

## Official source pages

- [Non-SNAP request signature](https://developers.doku.com/get-started-with-doku-api/signature-component/non-snap/signature-component-from-request-header)
- [Non-SNAP response signature](https://developers.doku.com/get-started-with-doku-api/signature-component/non-snap/signature-componen-from-response-header)
- [SNAP symmetric signature](https://developers.doku.com/get-started-with-doku-api/signature-component/snap/symmetric-signature)
- [SNAP asymmetric signature](https://developers.doku.com/get-started-with-doku-api/signature-component/snap/asymmetric-signature)
- [SNAP B2B token](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/get-token-api/b2b)

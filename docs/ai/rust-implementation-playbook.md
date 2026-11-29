# Rust implementation playbook for DOKU APIs

This guide translates a verified DOKU contract into Rust. It is not a crate API guarantee.

## Endpoint worksheet

Before writing code, capture method/path, Sandbox and Production host, protocol, auth, required headers, request fields, response fields, error codes, webhook/status lifecycle, idempotency/timeout rules, source URL and checked date.

## Recommended module separation inside a user's application

- doku/config.rs: environment, credentials and timeout.
- doku/signing/non_snap.rs: Non-SNAP request and response signing.
- doku/signing/snap_symmetric.rs: SNAP HMAC-SHA512.
- doku/signing/snap_asymmetric.rs: SNAP RSA transaction signing.
- doku/snap/token.rs: B2B/B2B2C token request and cache.
- doku/transport.rs: reqwest client, raw bytes and headers.
- doku/checkout.rs, doku/qris.rs, doku/virtual_account.rs: endpoint-specific operations.
- webhooks/doku.rs: raw-body signature verification and event parsing.

Do not force all products into one generic sign() function.

## Preserve exact body bytes

1. Serialize a typed request once using serde_json::to_vec.
2. Calculate the digest/signature using that byte vector.
3. Send the same vector with reqwest body(bytes).
4. Do not serialize the object again after signing.

This avoids key-order, whitespace and escaping drift. If an endpoint requires a special minified canonical representation, ensure the canonical byte form matches the documented wire body.

## Preserve exact request target

The signing target is generally the endpoint path, as specified by the exact signature page. If query parameters exist, confirm whether they are included and preserve exact encoding. Never sign a full origin URL if the spec asks for the path.

Build the URL and request target from the same validated endpoint definition.

## Timestamp handling

- Use UTC Z where the endpoint says UTC+0.
- Use merchant-local time with an explicit offset where the endpoint says local time.
- Do not assume all SNAP APIs share timestamp requirements.
- Avoid hard-coded WIB if a merchant may operate in another supported region.
- Use wall-clock time for DOKU signature timestamps and monotonic time for local timeout measurement.
- If official docs conflict, record the conflict and do not claim it is resolved.

## Request and response types

Prefer serde structs for stable contracts. Use serde rename attributes where DOKU uses snake_case or camelCase. Use Option only for documented optional fields. Preserve amount representation exactly: some APIs use integer IDR, others decimal strings with currency.

Do not normalize identifiers, leading spaces, leading zeros or fixed-width values without an explicit source rule. Use serde_json::Value only for changing/untyped areas and label them as such.

## HTTP and errors

- Set reasonable timeout and preserve TLS verification.
- Read response status, headers and raw bytes once.
- For Non-SNAP, verify response Signature where documented before trusting JSON.
- Keep transport errors distinct from HTTP errors and DOKU application codes.
- Do not automatically retry create-payment, refund or payout POST on timeout.
- Reconcile through Check Status or documented idempotency before retrying.

## Secrets

Use secret storage for Client ID, Secret Key, RSA private key/passphrase, access token, MCP API Key and any dedicated Refund/Payout/Wallet/Partner key. Never log authorization/signature headers. Never include credentials in tests, fixtures or Git history.

## Transport example (pattern only)

~~~rust
use reqwest::{Client, Method};
use serde::Serialize;

async fn send_json<T: Serialize>(
    client: &Client,
    method: Method,
    url: &str,
    body: &T,
) -> Result<reqwest::Response, Box<dyn std::error::Error + Send + Sync>> {
    // serde_json::Error and reqwest::Error are distinct error types.
    let bytes = serde_json::to_vec(body)?;
    let response = client
        .request(method, url)
        .header("Content-Type", "application/json")
        .body(bytes)
        .send()
        .await?;
    Ok(response)
}
~~~

Replace placeholder URL, headers and signing with the precise endpoint contract.

## Evidence and tests

For each operation add tests for canonical string, digest bytes, signature encoding, positive/negative verification, success/error fixtures, webhook validation and an opt-in Sandbox integration test. A function that signs and verifies its own output is a unit test, not proof of DOKU interoperability.

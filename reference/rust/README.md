# Rust reference snippets

This directory is a library of AI-readable implementation patterns. It is not a Cargo crate and snippets are not guaranteed to compile together. Copy only the relevant pattern into the target application, then adapt it to the exact DOKU endpoint contract.

## Snippets

- signatures/non_snap.rs: Non-SNAP HMAC-SHA256 request and response canonicalization.
- signatures/snap_symmetric.rs: SNAP HMAC-SHA512 transaction signature.
- signatures/snap_asymmetric.rs: SNAP RSA transaction and B2B token signatures, including encrypted PEM loading.
- webhook/handler-pattern.rs: Axum raw-body webhook processing sequence.

## Suggested Rust dependencies

These are common implementation choices, not official DOKU dependencies:
- reqwest with rustls-tls;
- serde and serde_json;
- hmac, sha2, base64, hex;
- openssl for encrypted PKCS#8/RSA private-key operations;
- axum for webhooks;
- chrono or time for explicit timezone-aware timestamps;
- uuid for request IDs where the endpoint accepts UUIDs.

Always confirm algorithm, timestamp, body canonicalization and required headers against the individual DOKU page.

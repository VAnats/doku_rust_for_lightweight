//! Signature verification helpers for inbound DOKU notifications.
//!
//! A valid signature is necessary but not sufficient: also enforce HTTPS,
//! timestamp freshness, idempotency, amount/currency matching, and valid
//! transaction state transitions in the merchant application.

use crate::{
    error::Result,
    signature::{sha256_digest_base64, verify_non_snap, verify_snap},
};

/// Verifies a Non-SNAP notification using its signed request headers.
///
/// Pass the exact request target (path and query, when any) observed by the
/// HTTP server and the raw request body bytes.
pub fn verify_non_snap_notification(
    client_id: &str,
    request_id: &str,
    request_timestamp: &str,
    request_target: &str,
    raw_body: &[u8],
    signature: &str,
    secret_key: &str,
) -> Result<bool> {
    let digest = sha256_digest_base64(raw_body);
    verify_non_snap(
        signature,
        secret_key,
        client_id,
        request_id,
        request_timestamp,
        request_target,
        Some(&digest),
    )
}

/// Verifies a SNAP notification using the SNAP symmetric transactional formula.
pub fn verify_snap_notification(
    signature: &str,
    client_secret: &str,
    http_method: &str,
    request_target: &str,
    access_token: &str,
    raw_body: &[u8],
    timestamp: &str,
) -> Result<bool> {
    verify_snap(
        signature,
        client_secret,
        http_method,
        request_target,
        access_token,
        raw_body,
        timestamp,
    )
}

use base64::{engine::general_purpose::STANDARD, Engine as _};
use hmac::{Hmac, Mac};
use sha2::{Digest, Sha256};

use crate::error::{DokuError, Result};

type HmacSha256 = Hmac<Sha256>;

/// SHA-256 digest of the exact HTTP body, encoded as Base64.
///
/// DOKU Non-SNAP applies the Digest component to POST requests. The bytes
/// passed here must be the same bytes sent over the wire.
pub fn sha256_digest_base64(body: &[u8]) -> String {
    STANDARD.encode(Sha256::digest(body))
}

/// Builds the newline-delimited canonical message used by Non-SNAP.
///
/// digest is Some for POST requests and None for methods where DOKU does not
/// require a request-body digest.
pub fn non_snap_string_to_sign(
    client_id: &str,
    request_id: &str,
    request_timestamp: &str,
    request_target: &str,
    digest: Option<&str>,
) -> String {
    let mut value = format!(
        "Client-Id:{client_id}\nRequest-Id:{request_id}\nRequest-Timestamp:{request_timestamp}\nRequest-Target:{request_target}"
    );

    if let Some(digest) = digest {
        value.push_str("\nDigest:");
        value.push_str(digest);
    }

    value
}

/// Generates HMACSHA256=<base64> for DOKU Non-SNAP.
pub fn sign_non_snap(
    secret_key: &str,
    client_id: &str,
    request_id: &str,
    request_timestamp: &str,
    request_target: &str,
    digest: Option<&str>,
) -> Result<String> {
    let canonical = non_snap_string_to_sign(
        client_id,
        request_id,
        request_timestamp,
        request_target,
        digest,
    );
    let mut mac = HmacSha256::new_from_slice(secret_key.as_bytes())
        .map_err(|error| DokuError::Crypto(error.to_string()))?;
    mac.update(canonical.as_bytes());
    Ok(format!("HMACSHA256={}", STANDARD.encode(mac.finalize().into_bytes())))
}

/// Verifies a Non-SNAP signature using a constant-time HMAC comparison.
pub fn verify_non_snap(
    signature: &str,
    secret_key: &str,
    client_id: &str,
    request_id: &str,
    timestamp: &str,
    request_target: &str,
    digest: Option<&str>,
) -> Result<bool> {
    let encoded = signature
        .strip_prefix("HMACSHA256=")
        .ok_or(DokuError::InvalidSignature)?;
    let signature_bytes = STANDARD
        .decode(encoded)
        .map_err(|_| DokuError::InvalidSignature)?;
    let canonical = non_snap_string_to_sign(
        client_id,
        request_id,
        timestamp,
        request_target,
        digest,
    );
    let mut mac = HmacSha256::new_from_slice(secret_key.as_bytes())
        .map_err(|error| DokuError::Crypto(error.to_string()))?;
    mac.update(canonical.as_bytes());
    Ok(mac.verify_slice(&signature_bytes).is_ok())
}

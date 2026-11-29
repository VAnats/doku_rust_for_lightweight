//! SNAP symmetric transaction signature.
//! Source: https://developers.doku.com/get-started-with-doku-api/signature-component/snap/symmetric-signature.md

use base64::{engine::general_purpose::STANDARD, Engine as _};
use hmac::{Hmac, Mac};
use sha2::{Digest, Sha256, Sha512};

type HmacSha512 = Hmac<Sha512>;

pub fn snap_body_hash_hex(raw_minified_json_body: &[u8]) -> String {
    hex::encode(Sha256::digest(raw_minified_json_body))
}

pub fn snap_symmetric_string_to_sign(
    http_method: &str,
    endpoint_path: &str,
    access_token_without_bearer: &str,
    raw_minified_json_body: &[u8],
    timestamp: &str,
) -> String {
    format!(
        "{}:{}:{}:{}:{}",
        http_method.to_ascii_uppercase(),
        endpoint_path,
        access_token_without_bearer,
        snap_body_hash_hex(raw_minified_json_body),
        timestamp
    )
}

pub fn sign_snap_symmetric(
    client_secret: &str,
    http_method: &str,
    endpoint_path: &str,
    access_token_without_bearer: &str,
    raw_minified_json_body: &[u8],
    timestamp: &str,
) -> Result<String, hmac::digest::InvalidLength> {
    let canonical = snap_symmetric_string_to_sign(
        http_method,
        endpoint_path,
        access_token_without_bearer,
        raw_minified_json_body,
        timestamp,
    );

    let mut mac = HmacSha512::new_from_slice(client_secret.as_bytes())?;
    mac.update(canonical.as_bytes());
    Ok(STANDARD.encode(mac.finalize().into_bytes()))
}

// Important: the body passed here must be the exact minified JSON bytes
// sent on the wire. The access token in the canonical message has no
// "Bearer " prefix. Timestamp format comes from the specific API page.

//! Non-SNAP signing patterns.
//! Source: https://developers.doku.com/get-started-with-doku-api/signature-component/non-snap/signature-component-from-request-header.md
//! Response source: https://developers.doku.com/get-started-with-doku-api/signature-component/non-snap/signature-componen-from-response-header.md

use base64::{engine::general_purpose::STANDARD, Engine as _};
use hmac::{Hmac, Mac};
use sha2::{Digest, Sha256};

type HmacSha256 = Hmac<Sha256>;

pub fn body_digest_base64(raw_json_body: &[u8]) -> String {
    STANDARD.encode(Sha256::digest(raw_json_body))
}

pub fn request_string_to_sign(
    client_id: &str,
    request_id: &str,
    request_timestamp: &str,
    request_target: &str,
    digest: Option<&str>,
) -> String {
    let mut parts = vec![
        format!("Client-Id:{client_id}"),
        format!("Request-Id:{request_id}"),
        format!("Request-Timestamp:{request_timestamp}"),
        format!("Request-Target:{request_target}"),
    ];

    if let Some(digest) = digest {
        parts.push(format!("Digest:{digest}"));
    }

    parts.join("\n")
}

pub fn sign_request(
    secret_key: &str,
    client_id: &str,
    request_id: &str,
    request_timestamp: &str,
    request_target: &str,
    raw_body: Option<&[u8]>,
) -> Result<String, hmac::digest::InvalidLength> {
    let digest = raw_body.map(body_digest_base64);
    let canonical = request_string_to_sign(
        client_id,
        request_id,
        request_timestamp,
        request_target,
        digest.as_deref(),
    );

    let mut mac = HmacSha256::new_from_slice(secret_key.as_bytes())?;
    mac.update(canonical.as_bytes());

    Ok(format!(
        "HMACSHA256={}",
        STANDARD.encode(mac.finalize().into_bytes())
    ))
}

/// Response signature has Response-Timestamp instead of Request-Timestamp.
/// For a POST response, digest is derived from exact raw response bytes.
pub fn response_string_to_sign(
    client_id: &str,
    request_id: &str,
    response_timestamp: &str,
    request_target: &str,
    digest: Option<&str>,
) -> String {
    let mut parts = vec![
        format!("Client-Id:{client_id}"),
        format!("Request-Id:{request_id}"),
        format!("Response-Timestamp:{response_timestamp}"),
        format!("Request-Target:{request_target}"),
    ];

    if let Some(digest) = digest {
        parts.push(format!("Digest:{digest}"));
    }

    parts.join("\n")
}

pub fn verify_response_signature(
    signature_header: &str,
    secret_key: &str,
    client_id: &str,
    request_id: &str,
    response_timestamp: &str,
    request_target: &str,
    raw_response_body: Option<&[u8]>,
) -> Result<bool, Box<dyn std::error::Error>> {
    let encoded = signature_header
        .strip_prefix("HMACSHA256=")
        .ok_or("unexpected DOKU Signature header prefix")?;
    let signature = STANDARD.decode(encoded)?;
    let digest = raw_response_body.map(body_digest_base64);
    let canonical = response_string_to_sign(
        client_id,
        request_id,
        response_timestamp,
        request_target,
        digest.as_deref(),
    );

    let mut mac = HmacSha256::new_from_slice(secret_key.as_bytes())?;
    mac.update(canonical.as_bytes());

    Ok(mac.verify_slice(&signature).is_ok())
}

use base64::{engine::general_purpose::STANDARD, Engine as _};
use hmac::Mac;
use rsa::{
    pkcs1::DecodeRsaPrivateKey,
    pkcs8::DecodePrivateKey,
    Pkcs1v15Sign, RsaPrivateKey,
};
use sha2::{Digest, Sha256};

use crate::error::{DokuError, Result};

/// Lowercase hexadecimal SHA-256 of a minified JSON body.
pub fn snap_body_hash_hex(body: &[u8]) -> String {
    hex::encode(Sha256::digest(body))
}

/// Builds the DOKU SNAP transactional stringToSign.
pub fn snap_string_to_sign(
    http_method: &str,
    endpoint_path: &str,
    access_token: &str,
    body: &[u8],
    timestamp: &str,
) -> String {
    format!(
        "{}:{}:{}:{}:{}",
        http_method.to_ascii_uppercase(),
        endpoint_path,
        access_token,
        snap_body_hash_hex(body),
        timestamp
    )
}

/// Generates the Base64 HMAC-SHA512 signature for SNAP transactions.
///
/// Pass the same compact JSON bytes that will be sent in the HTTP request.
/// For an endpoint without a body, pass an empty byte slice.
pub fn sign_snap(
    client_secret: &str,
    http_method: &str,
    endpoint_path: &str,
    access_token: &str,
    body: &[u8],
    timestamp: &str,
) -> Result<String> {
    let canonical = snap_string_to_sign(
        http_method,
        endpoint_path,
        access_token,
        body,
        timestamp,
    );
    let mut mac = hmac::Hmac::<sha2::Sha512>::new_from_slice(client_secret.as_bytes())
        .map_err(|error| DokuError::Crypto(error.to_string()))?;
    mac.update(canonical.as_bytes());
    Ok(STANDARD.encode(mac.finalize().into_bytes()))
}

/// Verifies a SNAP HMAC-SHA512 signature using a constant-time comparison.
pub fn verify_snap(
    signature: &str,
    client_secret: &str,
    http_method: &str,
    endpoint_path: &str,
    access_token: &str,
    body: &[u8],
    timestamp: &str,
) -> Result<bool> {
    let signature_bytes = STANDARD
        .decode(signature)
        .map_err(|_| DokuError::InvalidSignature)?;
    let canonical = snap_string_to_sign(
        http_method,
        endpoint_path,
        access_token,
        body,
        timestamp,
    );
    let mut mac = hmac::Hmac::<sha2::Sha512>::new_from_slice(client_secret.as_bytes())
        .map_err(|error| DokuError::Crypto(error.to_string()))?;
    mac.update(canonical.as_bytes());
    Ok(mac.verify_slice(&signature_bytes).is_ok())
}

/// Signs the SNAP B2B access-token message with a merchant RSA private key.
///
/// DOKU specifies client_id|timestamp signed with SHA256withRSA (PKCS#1 v1.5).
/// PKCS#8 and PKCS#1 PEM private keys are accepted.
pub fn sign_snap_b2b_token(
    private_key_pem: &str,
    client_id: &str,
    timestamp: &str,
) -> Result<String> {
    let key = match RsaPrivateKey::from_pkcs8_pem(private_key_pem) {
        Ok(key) => key,
        Err(_) => RsaPrivateKey::from_pkcs1_pem(private_key_pem)
            .map_err(|error| DokuError::Crypto(error.to_string()))?,
    };
    let message = format!("{client_id}|{timestamp}");
    let digest = Sha256::digest(message.as_bytes());
    let signature = key
        .sign(Pkcs1v15Sign::new::<Sha256>(), &digest)
        .map_err(|error| DokuError::Crypto(error.to_string()))?;
    Ok(STANDARD.encode(signature))
}

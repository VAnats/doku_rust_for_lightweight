//! SNAP asymmetric transaction and B2B token signature patterns.
//! Source: https://developers.doku.com/get-started-with-doku-api/signature-component/snap/asymmetric-signature.md
//! B2B token source: https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/get-token-api/b2b.md

use base64::{engine::general_purpose::STANDARD, Engine as _};
use openssl::{
    hash::MessageDigest,
    pkey::PKey,
    sign::Signer,
};
use sha2::{Digest, Sha256};

fn rsa_sha256_sign(
    private_key_pem: &[u8],
    passphrase: &[u8],
    message: &[u8],
) -> Result<String, Box<dyn std::error::Error>> {
    // DOKU's asymmetric guide describes passphrase-protected PKCS#8 PEM.
    let private_key =
        PKey::private_key_from_pem_passphrase(private_key_pem, passphrase)?;

    let mut signer = Signer::new(MessageDigest::sha256(), &private_key)?;
    signer.update(message)?;
    let signature = signer.sign_to_vec()?;

    Ok(STANDARD.encode(signature))
}

/// SNAP B2B token signature: client_ID + "|" + X-TIMESTAMP.
pub fn sign_snap_b2b_token(
    private_key_pem: &[u8],
    passphrase: &[u8],
    client_id: &str,
    x_timestamp: &str,
) -> Result<String, Box<dyn std::error::Error>> {
    let canonical = format!("{client_id}|{x_timestamp}");
    rsa_sha256_sign(private_key_pem, passphrase, canonical.as_bytes())
}

/// SNAP asymmetric transaction string is different from symmetric:
/// HTTPMethod:EndpointPath:lowercase_hex_sha256(minified_body):Timestamp
/// There is NO access-token component in this asymmetric canonical string.
pub fn sign_snap_asymmetric_transaction(
    private_key_pem: &[u8],
    passphrase: &[u8],
    http_method: &str,
    endpoint_path: &str,
    raw_minified_json_body: &[u8],
    timestamp: &str,
) -> Result<String, Box<dyn std::error::Error>> {
    let body_hash = hex::encode(Sha256::digest(raw_minified_json_body));
    let canonical = format!(
        "{}:{}:{}:{}",
        http_method.to_ascii_uppercase(),
        endpoint_path,
        body_hash,
        timestamp
    );

    rsa_sha256_sign(private_key_pem, passphrase, canonical.as_bytes())
}

// Confirm the private-key PEM encryption cipher, passphrase convention,
// key registration and timestamp rule with the selected current DOKU guide.
// Do not use this asymmetric function for SNAP symmetric endpoints.

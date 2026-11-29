use doku_rust::signature::{
    non_snap_response_string_to_sign, non_snap_string_to_sign, sign_non_snap, sign_snap,
    snap_body_hash_hex, snap_string_to_sign, verify_non_snap, verify_non_snap_response,
    verify_snap,
};

#[test]
fn non_snap_canonical_message_has_expected_components() {
    let value = non_snap_string_to_sign(
        "MCH-TEST",
        "request-1",
        "2026-01-01T00:00:00Z",
        "/checkout/v1/payment",
        Some("digest"),
    );

    assert_eq!(
        value,
        "Client-Id:MCH-TEST\nRequest-Id:request-1\nRequest-Timestamp:2026-01-01T00:00:00Z\nRequest-Target:/checkout/v1/payment\nDigest:digest"
    );
}

#[test]
fn non_snap_signature_can_be_verified() {
    let signature = sign_non_snap(
        "test-secret",
        "MCH-TEST",
        "request-1",
        "2026-01-01T00:00:00Z",
        "/checkout/v1/payment",
        Some("digest"),
    )
    .unwrap();

    assert!(signature.starts_with("HMACSHA256="));
    assert!(
        verify_non_snap(
            &signature,
            "test-secret",
            "MCH-TEST",
            "request-1",
            "2026-01-01T00:00:00Z",
            "/checkout/v1/payment",
            Some("digest"),
        )
        .unwrap()
    );
    assert!(
        !verify_non_snap(
            &signature,
            "wrong-secret",
            "MCH-TEST",
            "request-1",
            "2026-01-01T00:00:00Z",
            "/checkout/v1/payment",
            Some("digest"),
        )
        .unwrap()
    );
}

#[test]
fn snap_body_hash_is_lowercase_hex_sha256() {
    let hash = snap_body_hash_hex(br#"{"amount":10000}"#);

    assert_eq!(hash.len(), 64);
    assert!(
        hash.bytes()
            .all(|byte| byte.is_ascii_hexdigit() && !byte.is_ascii_uppercase())
    );
}

#[test]
fn snap_canonical_message_uses_documented_order() {
    let body = br#"{"amount":10000}"#;
    let value = snap_string_to_sign(
        "post",
        "/snap/endpoint",
        "token",
        body,
        "2026-01-01T00:00:00Z",
    );

    assert_eq!(
        value,
        format!(
            "POST:/snap/endpoint:token:{}:2026-01-01T00:00:00Z",
            snap_body_hash_hex(body)
        )
    );
}

#[test]
fn snap_signature_can_be_verified() {
    let body = br#"{"amount":10000}"#;
    let signature = sign_snap(
        "test-secret",
        "POST",
        "/snap/endpoint",
        "token",
        body,
        "2026-01-01T00:00:00Z",
    )
    .unwrap();

    assert!(
        verify_snap(
            &signature,
            "test-secret",
            "POST",
            "/snap/endpoint",
            "token",
            body,
            "2026-01-01T00:00:00Z",
        )
        .unwrap()
    );
}

#[test]
fn non_snap_response_signature_can_be_verified() {
    let body = br#"{"responseCode":"200"}"#;
    let digest = doku_rust::signature::sha256_digest_base64(body);
    let canonical = non_snap_response_string_to_sign(
        "MCH-TEST",
        "request-1",
        "2026-01-01T00:00:00Z",
        "/checkout/v1/payment",
        Some(&digest),
    );

    use base64::{engine::general_purpose::STANDARD, Engine as _};
    use hmac::{Hmac, Mac};
    use sha2::Sha256;

    let mut mac = Hmac::<Sha256>::new_from_slice(b"test-secret").unwrap();
    mac.update(canonical.as_bytes());
    let signature = format!(
        "HMACSHA256={}",
        STANDARD.encode(mac.finalize().into_bytes())
    );

    assert!(
        verify_non_snap_response(
            &signature,
            "test-secret",
            "MCH-TEST",
            "request-1",
            "2026-01-01T00:00:00Z",
            "/checkout/v1/payment",
            Some(body),
        )
        .unwrap()
    );
    assert!(
        !verify_non_snap_response(
            &signature,
            "wrong-secret",
            "MCH-TEST",
            "request-1",
            "2026-01-01T00:00:00Z",
            "/checkout/v1/payment",
            Some(body),
        )
        .unwrap()
    );
}

//! Cryptographic helpers for the two DOKU API signature families.

mod non_snap;
mod snap;

pub use non_snap::{
    non_snap_response_string_to_sign, non_snap_string_to_sign, sha256_digest_base64,
    sign_non_snap, verify_non_snap, verify_non_snap_response,
};
pub use snap::{
    sign_snap, sign_snap_b2b_token, snap_body_hash_hex, snap_string_to_sign, verify_snap,
};

use thiserror::Error;

/// Errors returned by this crate.
#[derive(Debug, Error)]
pub enum DokuError {
    #[error("HTTP transport error: {0}")]
    Http(#[from] reqwest::Error),

    #[error("JSON serialization or deserialization error: {0}")]
    Json(#[from] serde_json::Error),

    #[error("invalid client configuration: {0}")]
    InvalidConfig(String),

    #[error("invalid API path: {0}")]
    InvalidPath(String),

    #[error("DOKU returned HTTP {status}: {body}")]
    Api { status: u16, body: String },

    #[error("cryptographic operation failed: {0}")]
    Crypto(String),

    #[error("invalid signature encoding or format")]
    InvalidSignature,
}

pub type Result<T> = std::result::Result<T, DokuError>;

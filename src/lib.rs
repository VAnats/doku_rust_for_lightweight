#![forbid(unsafe_code)]
//! Unofficial Rust integration client for DOKU payment APIs.
//!
//! The crate deliberately keeps DOKU's Non-SNAP and SNAP signing schemes
//! separate. API payloads remain serde-compatible so merchant-specific fields
//! and newly released DOKU endpoints can be used without waiting for a release.

pub mod client;
pub mod config;
pub mod error;
pub mod signature;
pub mod webhook;

pub use client::{DokuClient, SnapTokenResponse};
pub use config::{ClientConfig, Environment};
pub use error::{DokuError, Result};

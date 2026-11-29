//! Framework-neutral webhook handling outline.
//! This is a control-flow example, not a universal DOKU notification verifier.
//! The signature headers and verification formula must be selected per product.

use axum::{
    body::Bytes,
    extract::State,
    http::{HeaderMap, StatusCode},
    response::IntoResponse,
};

#[derive(Clone)]
pub struct AppState {
    // Inject merchant config, database pool and durable job/outbox sender.
}

pub async fn doku_notification(
    State(state): State<AppState>,
    headers: HeaderMap,
    raw_body: Bytes,
) -> impl IntoResponse {
    // 1. Extract only the headers specified by this DOKU product.
    // 2. Verify signature against raw_body BEFORE parsing JSON.
    // 3. Validate signed timestamp freshness where the protocol specifies it.
    // 4. Parse the product-specific event into a typed serde struct.
    // 5. Validate merchant reference, DOKU reference, amount, currency and state.
    // 6. Insert an idempotency/event row with a database uniqueness constraint.
    // 7. Persist state transition and enqueue fulfilment atomically.
    // 8. Return the exact acknowledgement DOKU expects for this notification.

    let _ = (state, headers, raw_body);

    // Placeholder only. Replace with the documented DOKU response and error handling.
    StatusCode::NOT_IMPLEMENTED
}

# DOKU Rust

Unofficial Rust client and integration reference for the DOKU developer platform.

This repository is intended to become a practical Rust counterpart to the official DOKU libraries. The official SDK list currently names Node.js, Java, PHP, Python, and Go; this project is an independent community implementation, not an official DOKU SDK.

- **Crate:** doku-rust
- **Library:** doku_rust
- **Repository:** https://github.com/VAnats/doku_rust_for_lightweight
- **Official API reference:** https://developers.doku.com/
- **Official product documentation:** https://docs.doku.com/

## What is included

| Area | Current implementation |
|---|---|
| Environment selection | Sandbox and production base URLs |
| Non-SNAP authentication | HMAC-SHA256 request signature, POST digest and response-signature verifier |
| SNAP B2B token | RSA SHA256withRSA signing and token request |
| SNAP transactions | HMAC-SHA512 signing and generic signed HTTP request |
| DOKU Checkout | Create-payment helper |
| Notifications | Non-SNAP and SNAP signature verification helpers |
| API payloads | Generic Serde payloads and JSON responses |
| Quality | Unit tests and GitHub Actions CI |

The generic request methods make additional documented endpoints callable with their official request paths and payloads. Endpoint-specific typed request/response models are an incremental workstream; see [coverage and implementation status](docs/coverage.md). Do not interpret a generic transport method as proof that every DOKU product has been implemented or enabled for a merchant.

## Quick start

Add the crate from Git:

~~~toml
[dependencies]
doku-rust = { git = "https://github.com/VAnats/doku_rust_for_lightweight", branch = "main" }
serde_json = "1"
tokio = { version = "1", features = ["macros", "rt-multi-thread"] }
~~~

Use environment variables rather than hard-coding credentials:

~~~bash
export DOKU_CLIENT_ID="YOUR_CLIENT_ID"
export DOKU_SECRET_KEY="YOUR_SECRET_KEY"
~~~

Create a Checkout payment in Sandbox:

~~~rust
use doku_rust::{ClientConfig, DokuClient, Environment};
use serde_json::json;

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let client = DokuClient::new(ClientConfig::new(
        std::env::var("DOKU_CLIENT_ID")?,
        std::env::var("DOKU_SECRET_KEY")?,
        Environment::Sandbox,
    ))?;

    let payload = json!({
        "order": {
            "amount": 20000,
            "invoice_number": "INV-RUST-SANDBOX-0001"
        },
        "payment": { "payment_due_date": 60 }
    });

    let result = client.create_checkout_payment(&payload).await?;
    println!("{}", serde_json::to_string_pretty(&result)?);
    Ok(())
}
~~~

Run the example with:

~~~bash
cargo run --example checkout
~~~

## Documentation map

- [Start here: integration lifecycle](docs/README.md)
- [Coverage and implementation status](docs/coverage.md)
- [Authentication and signature algorithms](docs/authentication-signatures.md)
- [DOKU Checkout](docs/checkout.md)
- [Direct API: SNAP and Non-SNAP](docs/direct-api.md)
- [Payment channel guide](docs/payment-channels.md)
- [Notifications, webhooks and reconciliation](docs/notifications.md)
- [Refund, payout and settlement](docs/refund-payout-settlement.md)
- [FlexiBill, PayChat, Wallet and Partner APIs](docs/billing-wallet-partner.md)
- [DOKU MCP Server](docs/mcp-server.md)
- [Testing, deployment and production checklist](docs/testing-production.md)
- [Official documentation index](docs/official-reference-index.md)

## Important integration rules

1. Start in Sandbox and use Sandbox credentials with the Sandbox host.
2. Keep Non-SNAP and SNAP signing implementations separate.
3. Persist your own immutable order/invoice reference and send a unique request ID for every API call.
4. Verify the authenticity of notifications before changing payment state.
5. Make notification handling idempotent and reconcile ambiguous outcomes through the documented Check Status API.
6. Never trust a browser redirect as the source of payment truth.
7. Do not log Client Secret, private keys, access tokens, card data, or full sensitive payloads.
8. Enable only payment channels activated for the merchant in DOKU Dashboard.

## Project status and support

This is an independent community codebase. It is not reviewed, endorsed, or supported by DOKU. API paths, signatures, channel requirements and product availability can change. Confirm the current source documentation and merchant-specific integration notes before production use.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the contribution workflow and [SECURITY.md](SECURITY.md) for credential and vulnerability handling.

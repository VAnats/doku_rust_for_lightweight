use doku_rust::{ClientConfig, DokuClient, Environment};
use serde_json::json;

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let client_id = std::env::var("DOKU_CLIENT_ID")?;
    let secret_key = std::env::var("DOKU_SECRET_KEY")?;

    let client = DokuClient::new(ClientConfig::new(
        client_id,
        secret_key,
        Environment::Sandbox,
    ))?;

    let request = json!({
        "order": {
            "amount": 20000,
            "invoice_number": "INV-RUST-SANDBOX-0001"
        },
        "payment": {
            "payment_due_date": 60
        }
    });

    let response = client.create_checkout_payment(&request).await?;
    println!("{}", serde_json::to_string_pretty(&response)?);
    Ok(())
}

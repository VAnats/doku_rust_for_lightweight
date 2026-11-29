use doku_rust::{ClientConfig, DokuClient, Environment};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let client_id = std::env::var("DOKU_CLIENT_ID")?;
    let secret_key = std::env::var("DOKU_SECRET_KEY")?;
    let private_key = std::fs::read_to_string(std::env::var("DOKU_PRIVATE_KEY_PEM")?)?;

    let client = DokuClient::new(ClientConfig::new(
        client_id,
        secret_key,
        Environment::Sandbox,
    ))?;

    let token = client.snap_get_b2b_token(&private_key).await?;
    println!("token type: {:?}", token.token_type);
    println!("expires in: {:?}", token.expires_in);
    // Never print or log token.access_token in production.
    Ok(())
}

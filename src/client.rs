use reqwest::{Method, Url};
use serde::{de::DeserializeOwned, Deserialize, Serialize};
use uuid::Uuid;

use crate::{
    config::ClientConfig,
    error::{DokuError, Result},
    signature::{sha256_digest_base64, sign_non_snap, sign_snap, sign_snap_b2b_token},
};

const CHECKOUT_CREATE_PAYMENT_PATH: &str = "/checkout/v1/payment";
const SNAP_B2B_TOKEN_PATH: &str = "/authorization/v1/access-token/b2b";

/// Minimal response model for SNAP B2B token retrieval.
#[derive(Debug, Clone, Deserialize)]
pub struct SnapTokenResponse {
    #[serde(alias = "accessToken")]
    pub access_token: String,
    #[serde(default, alias = "tokenType")]
    pub token_type: Option<String>,
    #[serde(default, alias = "expiresIn")]
    pub expires_in: Option<u64>,
}

/// DOKU HTTP client with merchant credentials.
pub struct DokuClient {
    config: ClientConfig,
    http: reqwest::Client,
}

impl DokuClient {
    pub fn new(config: ClientConfig) -> Result<Self> {
        if config.client_id.trim().is_empty() {
            return Err(DokuError::InvalidConfig("Client ID must not be empty".into()));
        }
        if config.secret_key.trim().is_empty() {
            return Err(DokuError::InvalidConfig("Secret Key must not be empty".into()));
        }

        let http = reqwest::Client::builder()
            .timeout(config.request_timeout)
            .connect_timeout(std::time::Duration::from_secs(10))
            .build()?;

        Ok(Self { config, http })
    }

    pub fn environment(&self) -> crate::config::Environment {
        self.config.environment
    }

    fn base_url(&self) -> Result<Url> {
        Url::parse(self.config.environment.base_url())
            .map_err(|error| DokuError::InvalidConfig(error.to_string()))
    }

    fn endpoint_url(&self, path: &str) -> Result<Url> {
        validate_path(path)?;
        self.base_url()?
            .join(path)
            .map_err(|error| DokuError::InvalidPath(error.to_string()))
    }

    /// Sends a DOKU Non-SNAP request. The body is serialized once and the same
    /// bytes are used for both the Digest header and the outgoing request.
    pub async fn non_snap_request<T, B>(
        &self,
        method: Method,
        path: &str,
        payload: Option<&B>,
    ) -> Result<T>
    where
        T: DeserializeOwned,
        B: Serialize + ?Sized,
    {
        let url = self.endpoint_url(path)?;
        let body = match payload {
            Some(value) => serde_json::to_vec(value)?,
            None => Vec::new(),
        };

        let request_id = Uuid::new_v4().to_string();
        let timestamp = chrono::Utc::now()
            .to_rfc3339_opts(chrono::SecondsFormat::Secs, true);
        let digest = if method == Method::POST {
            Some(sha256_digest_base64(&body))
        } else {
            None
        };

        let signature = sign_non_snap(
            &self.config.secret_key,
            &self.config.client_id,
            &request_id,
            &timestamp,
            path,
            digest.as_deref(),
        )?;

        let mut request = self
            .http
            .request(method.clone(), url)
            .header("Client-Id", &self.config.client_id)
            .header("Request-Id", request_id)
            .header("Request-Timestamp", timestamp)
            .header("Signature", signature)
            .header("Accept", "application/json")
            .header("Content-Type", "application/json");

        if let Some(digest) = digest {
            request = request.header("Digest", digest);
        }

        let response = request.body(body).send().await?;
        decode_response(response).await
    }

    /// Creates a DOKU Checkout payment and returns DOKU's JSON response.
    ///
    /// Request properties are represented as a serde payload so newly added
    /// optional Checkout fields remain usable without waiting for a release.
    pub async fn create_checkout_payment<B>(&self, payload: &B) -> Result<serde_json::Value>
    where
        B: Serialize + ?Sized,
    {
        self.non_snap_request(Method::POST, CHECKOUT_CREATE_PAYMENT_PATH, Some(payload))
            .await
    }

    /// Retrieves a SNAP B2B access token using the merchant RSA private key.
    pub async fn snap_get_b2b_token(
        &self,
        private_key_pem: &str,
    ) -> Result<SnapTokenResponse> {
        let path = SNAP_B2B_TOKEN_PATH;
        let url = self.endpoint_url(path)?;
        let timestamp = chrono::Utc::now()
            .to_rfc3339_opts(chrono::SecondsFormat::Secs, true);
        let signature = sign_snap_b2b_token(
            private_key_pem,
            &self.config.client_id,
            &timestamp,
        )?;
        let body = br#"{"grantType":"client_credentials"}"#;

        let response = self
            .http
            .post(url)
            .header("X-SIGNATURE", signature)
            .header("X-TIMESTAMP", timestamp)
            .header("X-CLIENT-KEY", &self.config.client_id)
            .header("Content-Type", "application/json")
            .header("Accept", "application/json")
            .body(body.as_slice())
            .send()
            .await?;

        decode_response(response).await
    }

    /// Sends a generic SNAP transaction request for any documented endpoint.
    ///
    /// The payload is serialized once to compact JSON; those exact bytes are
    /// signed and sent. Use endpoint-specific request structures from DOKU
    /// documentation, or serde_json::Value for evolving payloads.
    #[allow(clippy::too_many_arguments)]
    pub async fn snap_request<T, B>(
        &self,
        method: Method,
        path: &str,
        access_token: &str,
        partner_id: &str,
        external_id: &str,
        channel_id: Option<&str>,
        payload: Option<&B>,
    ) -> Result<T>
    where
        T: DeserializeOwned,
        B: Serialize + ?Sized,
    {
        let url = self.endpoint_url(path)?;
        let body = match payload {
            Some(value) => serde_json::to_vec(value)?,
            None => Vec::new(),
        };
        let timestamp = snap_timestamp();
        let signature = sign_snap(
            &self.config.secret_key,
            method.as_str(),
            path,
            access_token,
            &body,
            &timestamp,
        )?;

        let mut request = self
            .http
            .request(method, url)
            .header("Authorization", format!("Bearer {access_token}"))
            .header("X-PARTNER-ID", partner_id)
            .header("X-EXTERNAL-ID", external_id)
            .header("X-TIMESTAMP", timestamp)
            .header("X-SIGNATURE", signature)
            .header("Content-Type", "application/json")
            .header("Accept", "application/json");

        if let Some(channel_id) = channel_id {
            request = request.header("CHANNEL-ID", channel_id);
        }

        let response = request.body(body).send().await?;
        decode_response(response).await
    }
}

fn snap_timestamp() -> String {
    // SNAP transaction APIs use a merchant-local timestamp with UTC+07:00.
    let jakarta_offset = chrono::FixedOffset::east_opt(7 * 60 * 60)
        .expect("UTC+07:00 is a valid fixed offset");
    chrono::Utc::now()
        .with_timezone(&jakarta_offset)
        .to_rfc3339_opts(chrono::SecondsFormat::Secs, false)
}

fn validate_path(path: &str) -> Result<()> {
    if !path.starts_with('/')
        || path.starts_with("//")
        || path.contains("://")
        || path.contains('#')
    {
        return Err(DokuError::InvalidPath(path.to_owned()));
    }
    Ok(())
}

async fn decode_response<T: DeserializeOwned>(response: reqwest::Response) -> Result<T> {
    let status = response.status();
    let bytes = response.bytes().await?;

    if !status.is_success() {
        return Err(DokuError::Api {
            status: status.as_u16(),
            body: String::from_utf8_lossy(&bytes).into_owned(),
        });
    }

    Ok(serde_json::from_slice(&bytes)?)
}

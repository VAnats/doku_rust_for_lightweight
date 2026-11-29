use std::{fmt, time::Duration};

/// DOKU API environment.
#[derive(Clone, Copy, Debug, Eq, PartialEq)]
pub enum Environment {
    Sandbox,
    Production,
}

impl Environment {
    pub const fn base_url(self) -> &'static str {
        match self {
            Self::Sandbox => "https://api-sandbox.doku.com/",
            Self::Production => "https://api.doku.com/",
        }
    }
}

/// Merchant credentials and HTTP settings.
///
/// The secret key is intentionally omitted from Debug output. Do not commit
/// credentials or place them in source control.
pub struct ClientConfig {
    pub(crate) environment: Environment,
    pub(crate) client_id: String,
    pub(crate) secret_key: String,
    pub(crate) request_timeout: Duration,
}

impl ClientConfig {
    pub fn new(
        client_id: impl Into<String>,
        secret_key: impl Into<String>,
        environment: Environment,
    ) -> Self {
        Self {
            environment,
            client_id: client_id.into(),
            secret_key: secret_key.into(),
            request_timeout: Duration::from_secs(30),
        }
    }

    pub fn sandbox(client_id: impl Into<String>, secret_key: impl Into<String>) -> Self {
        Self::new(client_id, secret_key, Environment::Sandbox)
    }

    pub fn production(client_id: impl Into<String>, secret_key: impl Into<String>) -> Self {
        Self::new(client_id, secret_key, Environment::Production)
    }

    pub fn with_timeout(mut self, timeout: Duration) -> Self {
        self.request_timeout = timeout;
        self
    }

    pub fn environment(&self) -> Environment {
        self.environment
    }

    pub fn client_id(&self) -> &str {
        &self.client_id
    }
}

impl fmt::Debug for ClientConfig {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.debug_struct("ClientConfig")
            .field("environment", &self.environment)
            .field("client_id", &self.client_id)
            .field("secret_key", &"[REDACTED]")
            .field("request_timeout", &self.request_timeout)
            .finish()
    }
}

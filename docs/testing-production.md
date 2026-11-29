# Testing and production readiness

## Sandbox first

Use the DOKU Sandbox host and Sandbox credentials. Use the official Sandbox Dashboard, demo site and simulation flow. Sandbox and Production have different base URLs and credential sets.

The Checkout create-payment example can be run using environment variables. For SNAP, store the RSA private key securely and retrieve a B2B token before making transactional requests.

## Local checks

~~~bash
cargo fmt --all -- --check
cargo test --all-targets --all-features
cargo clippy --all-targets --all-features -- -D warnings
~~~

CI runs the same checks on pull requests and pushes to feature branches.

## Integration test strategy

Create fixtures for each protocol and product:
- known canonical string-to-sign;
- expected digest;
- expected signature from a safe public documentation example or a generated local test key;
- valid and invalid notification signatures;
- success, pending, expired, failed and refunded responses;
- duplicate and out-of-order notifications;
- malformed JSON, non-2xx API errors and timeout/unknown outcome.

Never make a live money-moving Sandbox or Production call as part of the default unit-test suite. Contract tests should be explicitly opt-in and require named environment variables.

## Before Production

- [ ] Merchant and business onboarding completed and approved.
- [ ] Requested products and payment channels activated.
- [ ] Correct Production Client ID, Secret Key and key registration configured.
- [ ] Public key registered for SNAP where required.
- [ ] Production notification URL configured with HTTPS.
- [ ] Signature verification and timestamp freshness enabled.
- [ ] Duplicate notification and API request handling is idempotent.
- [ ] Transaction status reconciliation implemented.
- [ ] Amount, currency, merchant reference and channel validated.
- [ ] Refund and payout authorization controls implemented.
- [ ] Secrets stored in a secret manager and rotated by policy.
- [ ] Logs redact credentials, access tokens, private keys and cardholder data.
- [ ] Alerts cover webhook failures, reconciliation gaps and unusual declines.
- [ ] Settlement, refund and dispute operations reconciled with finance records.

## Operational design

Use an outbox or durable queue for order fulfilment after payment confirmation. Separate payment state from fulfilment state. Store the raw notification (or a suitably redacted immutable representation), signature validation result, request ID, processing timestamp and event outcome for auditability.

# DOKU interoperability test plan

The repository is a reference knowledge base, not a payment SDK. The tests here validate documented canonicalization rules and fixture integrity. They do not prove that a merchant credential, provider entitlement or production integration is active.

## Evidence layers

| Layer | What it proves | What it does not prove |
|---|---|---|
| Static catalogue audit | Metadata and cross-references are internally consistent | DOKU accepts the request |
| Local deterministic vector | Canonicalization and crypto output match a fixed test vector | DOKU generated or accepted that vector |
| Official example fixture | Parser/DTO handles the published example shape | Every provider/status variant is covered |
| Merchant Sandbox | Actual enabled merchant profile accepts request and returns expected response | Production readiness by itself |
| Production verification | Controlled live integration behaviour | Global availability to every merchant |

## Local fixture vectors

`tests/fixtures/signatures/hmac-vectors.json` contains synthetic deterministic vectors for Non-SNAP HMAC-SHA256 and SNAP symmetric HMAC-SHA512. The secret, merchant IDs, access token and body references are deliberately synthetic. These vectors detect changes to byte ordering, delimiters, body hashing, hex casing and base64 encoding. They are **not** copied from a DOKU-issued credential or a DOKU acceptance test.

Run:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

## Sandbox runbook

Run only after DOKU has enabled the target API/channel for the merchant's Sandbox profile and provided sandbox credentials. Store credentials in a local secret manager or GitHub Actions secrets; never in fixtures or commits.

For each run, record:
- run ID, date, sandbox profile label and operation ID;
- method, exact path, sanitized request/response, HTTP status and DOKU response code;
- signature algorithm/version and verification result;
- DOKU reference, merchant reference and X-EXTERNAL-ID after redaction/pseudonymization;
- notification arrival, acknowledgement status, duplicate replay outcome and final reconciled state.

### Minimum test matrix

- [ ] SNAP B2B token request and response; confirm accepted timestamp format.
- [ ] One VA create, Check Status and notification round-trip for each activated bank profile.
- [ ] QRIS generate, pending query, successful query and supported refund; use only simulator/test payment methods.
- [ ] Direct Debit/E-Wallet binding, payment, refund and notification variants only for activated providers.
- [ ] Checkout create, user payment simulation, notification, Check Status and cancellation where supported.
- [ ] Invalid signature, expired token, malformed required field, duplicate request ID, duplicate notification and timeout/reconciliation cases.
- [ ] Confirm 2xx notification acknowledgement and duplicate-event idempotency.

Do not perform a real charge/refund/transfer without explicit approval from the credential owner and a controlled test account. Never retry a financial request after timeout until the original reference has been reconciled.

## Sandbox evidence format

Add one sanitized JSON file per tested case under `tests/fixtures/sandbox/<operation-id>/<case>.json`. Include `_evidence` metadata: `status`, `run_id`, `tested_at`, `sandbox_profile_label`, `source_urls`, `request_redacted`, `response_redacted` and `assertions`. Do not include secrets, live access tokens, private keys, full account numbers, PAN or customer PII.

An item can only be labelled `TESTED_SANDBOX` when a real result from the correct merchant Sandbox account has been recorded and reviewed.

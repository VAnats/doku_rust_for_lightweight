# Coverage and implementation status

**Status is deliberately explicit.** The repository starts as an unofficial Rust foundation, not a claim that every product and every merchant-specific endpoint has already been implemented.

## Implemented in the initial codebase

| Capability | Status | Entry point |
|---|---|---|
| Sandbox / Production host selection | Implemented | ClientConfig, Environment |
| Non-SNAP POST digest | Implemented | sha256_digest_base64 |
| Non-SNAP canonical signature | Implemented | sign_non_snap |
| Non-SNAP signature verification | Implemented | verify_non_snap |
| Non-SNAP response signature verification | Implemented | verify_non_snap_response |
| SNAP B2B access-token RSA signature | Implemented | sign_snap_b2b_token |
| SNAP B2B token HTTP request | Implemented | snap_get_b2b_token |
| SNAP transactional HMAC-SHA512 | Implemented | sign_snap |
| Generic signed SNAP request | Implemented | snap_request |
| DOKU Checkout create payment | Implemented | create_checkout_payment |
| Non-SNAP notification signature verification | Implemented helper | verify_non_snap_notification |
| SNAP notification signature verification | Implemented helper | verify_snap_notification |
| Transport errors and non-2xx responses | Implemented | DokuError |

## Callable through the generic request layer

The following families can use non_snap_request or snap_request when the merchant has the required credentials, product activation and exact endpoint contract:

- SNAP Virtual Account (bank-specific variants), QRIS, e-Wallet, Direct Debit and KKI CPTS.
- Non-SNAP cards, e-Wallet, Paylater, digital banking and convenience-store integrations.
- Refund, status inquiry, card tokenization and other channel add-ons.
- Kirim DOKU and other signed payout endpoints where their protocol matches the implemented signature family.

This is a transport/signing capability, not a guarantee that every endpoint's request fields, special header, cryptographic variant, callback state machine or acquirer-specific rule has been wrapped or tested.

## Not yet implemented as typed Rust resources

- Complete typed request/response schemas for all banks and payment channels.
- Complete Checkout feature wrappers (configuration, cancellation, customer collection, promo, tokenization and every optional field).
- B2B2C token lifecycle and customer account-binding journeys.
- All channel-specific Non-SNAP Card/e-Wallet/Paylater/Convenience Store operations.
- Full refunds, disputes, settlement reports, split settlement and hold/release APIs.
- Kirim DOKU, Payout Link and the separate Refund Service product.
- FlexiBill, DOKU Biller, Account Billing, subscription APIs and PayChat APIs.
- Embedded Wallet, Sub Account V1/V2 and Partner API.
- Typed API error catalogue and all product-specific status mapping.
- Token caching, automatic refresh, retry policy, rate limiting and full replay-protected webhook middleware.

## Product documentation not represented as API calls

Payment Link, Digital Catalog, dashboard QRIS, Customer Static VA, Virtual Terminal, merchant onboarding, user/team management, dashboard reports, account security and mobile applications are primarily dashboard or operational product manuals in the current source index. These must be used as operational references, not fabricated as SDK methods.

## Protocol cautions

1. The signature code implements formulas currently stated in the linked official pages. DOKU may have product- or merchant-specific variations.
2. The initial generic SNAP request signs exactly the serialized payload bytes used for the request. Never mutate or re-serialize the body after signing.
3. The initial webhook helper assumes the documented SNAP symmetric transaction formula. Confirm the exact notification header set for the product before enabling it.
4. Non-SNAP response-header verification is available as a cryptographic helper; automatic response-header enforcement in DokuClient is not yet implemented.
5. Contract tests against DOKU Sandbox are not yet implemented.

## Roadmap

- [ ] Verify initial crate compiles and passes CI on stable Rust.
- [ ] Add golden signature fixtures from public DOKU examples.
- [ ] Add typed Checkout request/response and cancel/status operations.
- [ ] Add SNAP Virtual Account create/inquiry/status/refund wrappers.
- [ ] Add SNAP QRIS generate/query/refund/decode/payment/cancel wrappers.
- [ ] Add webhook event models, freshness checks and replay/idempotency examples.
- [ ] Add payment-channel-specific module and schema coverage.
- [ ] Add payout, FlexiBill, Wallet, Partner and PayChat modules from current specs.

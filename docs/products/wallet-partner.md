# Wallet and Partner APIs

## Embedded Wallet

Source: https://developers.doku.com/wallet-as-a-service/embedded-wallet.md

The current docs portal describes Embedded Wallet, including newer auth-capture updates. Distinguish wallet authorization, capture, reversal and ledger balance from ordinary payment acceptance state.

## Sub Account

Developer docs list Sub Account V1, V2 and V2 integration guide. Current product docs cover account management, collect and route, deposit system, fund oversight, dashboards/reports and FAQ.

Sources:
- https://developers.doku.com/wallet-as-a-service/sub-account.md
- https://developers.doku.com/wallet-as-a-service/sub-account/sub-account-v1.md
- https://developers.doku.com/wallet-as-a-service/sub-account/sub-account-v2.md
- https://developers.doku.com/wallet-as-a-service/sub-account/sub-account-v2/integration-guide.md

Do not assume V1 and V2 endpoints or semantics are interchangeable. V2 product updates include unified ledger, collect/route, fund oversight and deposit system changes.

## Partner API

Operations in the developer index:
- Check Requirements;
- Generate Token;
- Upload File;
- Business Registration;
- Create Business Lite;
- Get Business Data.

Source: https://developers.doku.com/partnership/partner-api.md

## AI implementation guidance

Extract auth and credential scope independently for each platform service. Wallet and sub-account flows require ledger-aware accounting, idempotent fund movement and reconciliation. Partner registration flows require file formats, identity/business requirements, token expiry and validation response handling. Never treat a wallet balance as a checkout payment status.

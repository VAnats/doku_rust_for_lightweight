# Refund, payout and settlement product map

These products are distinct money movement domains. Never reuse an auth scheme or endpoint body from a payment acceptance API unless the exact operation guide says so.

## Channel-specific refunds

Examples include card refund and QRIS refund. They refer to the original successful payment and have channel-specific fields, limits, refund support and status behavior.

## Refund Service

Developer reference operations:
- Health Check;
- Initiate Refund;
- Check Status Refund;
- Void;
- Notify.

Source: https://developers.doku.com/payout/refund-service.md

Product update pages include a Refund Service passcode-authentication change. Read current dedicated docs before choosing authentication.

## Kirim DOKU

Operations:
- Account Inquiry;
- Balance Inquiry;
- Transfer Bank;
- Check Status;
- Unpaid Notification;
- Refund Notification.

Source: https://developers.doku.com/payout/kirim-doku.md

Treat as payout/transfer. Extract bank destination validation, balance, transfer reference, idempotency, status and notification rules.

## Domestic Payouts

DOKU Docs covers domestic payouts, bank account validation, lists of banks/e-wallets/virtual accounts and Cash Out:
https://docs.doku.com/payouts/domestic-payouts.md

These pages may describe dashboard operations and product onboarding rather than all API endpoints.

## Finance and Settlement

Developer API reference lists:
- Split Settlement;
- Custom Settlement Report;
- Hold and Release Settlement;
- Bulk Registration Bank.

Product docs also cover settlement time, pricing/fees, transaction reports, settlement reports, refunds and chargebacks, custom settlement, split settlement and hold/release.

Sources:
- https://developers.doku.com/accept-payments/finance-and-settlement.md
- https://docs.doku.com/accept-payments/finance-and-settlement.md

## AI implementation rules

For each operation extract dedicated credentials, permissions, balance/currency semantics, maker-checker controls, idempotency, status, callbacks, fees and reconciliation. Keep refund state independent from payment state and settlement state independent from both.

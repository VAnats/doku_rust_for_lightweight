# Refund, payout and settlement

These capabilities move money or alter previously created transactions. They require stronger authorization, auditability and reconciliation than a simple payment-initiation request.

## Refunds

DOKU documents both channel-specific online refund endpoints and a separate Refund Service product. Full and partial refund availability depends on the original payment method, acquirer, merchant activation and status.

Before issuing a refund:
- confirm the original transaction is successful and belongs to the merchant;
- enforce an internal refund policy and authorization;
- prevent concurrent refunds from exceeding the captured amount;
- use a unique refund reference and idempotency controls;
- store the request and response;
- handle asynchronous refund notification and refund status;
- reconcile against settlement reports.

Do not infer the Refund Service authentication or endpoint from the payment API. It is a separate integration documented under the payout/refund section.

## Kirim DOKU / domestic payouts

The developer reference documents Kirim DOKU operations including:
- account inquiry;
- balance inquiry;
- bank transfer;
- check status;
- unpaid notification;
- refund notification.

The broader DOKU Docs portal also lists Domestic Payouts, bank-account validation, bank/e-wallet/VA lists and Cash Out. These are related products but not necessarily the same API contract.

Payout flow should validate beneficiary identity/account, enforce balance and limits, require appropriate maker-checker controls, submit the transfer, persist the DOKU response and reconcile final state through status and notification.

## Finance and settlement

Documented capabilities include settlement time, pricing/fees, transaction and settlement reports, refund/chargeback, custom settlement, split settlement, hold/release and bulk bank registration.

These flows affect treasury and accounting. Model at least:
- gross payment amount;
- fees and taxes;
- net settlement amount;
- settlement batch/reference;
- destination bank account;
- settlement status and effective date;
- refunds, chargebacks and reversals.

## Rust status

All of these product families are currently reference-documented only. The generic signed request layer can be reused after the exact API family, signature contract and request fields have been confirmed. Dedicated typed methods, status models and test fixtures are future work.

## Sources

- [Kirim DOKU](https://developers.doku.com/payout/kirim-doku)
- [Refund Service](https://developers.doku.com/payout/refund-service)
- [Refund initiation](https://developers.doku.com/payout/refund-service/initiate-refund)
- [DOKU Finance and Settlement](https://developers.doku.com/accept-payments/finance-and-settlement)
- [DOKU Docs Refund and Chargeback](https://docs.doku.com/accept-payments/finance-and-settlement/refund-and-chargeback)
- [Domestic Payouts](https://docs.doku.com/payouts/domestic-payouts)

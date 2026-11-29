# Payment channel engineering guide

DOKU exposes many payment channels. The exact method, endpoint, header set, lifecycle and merchant activation requirements are channel-specific. Always check the current DOKU page and the merchant's dashboard configuration.

## Virtual Account

Virtual Account flows typically create a payment code, return bank/VA instructions, receive payment notification and support inquiry/status operations. The official SNAP section has individual pages for each supported bank.

Do not assume every bank shares the same fields or channel code. The official library matrix distinguishes several VA features (DGPC, MGPC and DIPC); choose the feature documented for your merchant and bank.

## QRIS

The current SNAP QRIS guide describes these operations:

1. Generate QRIS for a customer order.
2. Query a QRIS payment.
3. Refund QRIS.
4. Decode QRIS.
5. Process a payment flow.
6. Cancel QRIS.

The generate operation listed in the guide is:
- Method: POST
- Path: /snap-adapter/b2b/v1.0/qr/qr-mpm-generate
- Environment hosts: Sandbox and Production standard API domains.

The exact request requires SNAP headers including partner ID, external ID, timestamp, signature, bearer token and any channel-specific parameters. Use the official QRIS specification for complete request and response schemas.

## e-Wallet

The SNAP documentation lists DANA, i.saku, OVO and ShopeePay. Capabilities differ: one-time payments, account binding, tokenization or recurring payment may be supported only by selected channels. Do not generalize one provider's account-binding sequence to another.

The older Non-SNAP section separately covers OVO Push Payment and LinkAja. Use the protocol actually specified for the product being activated.

## Direct Debit

Direct Debit requires a registration or account-binding stage for supported flows. DOKU describes tokenization and recurring schemes; the availability differs by bank. Some schemes require OTP/PIN verification for each payment, while recurring arrangements may authorize future charges after an initial customer approval.

The current SNAP reference lists Allo Bank, BRI, CIMB and Mandiri Direct Debit. Check the provider-specific guide before implementing binding, OTP, payment, unbinding or refund.

## Cards

Card integration can be a hosted payment page, host-to-host or JavaScript-assisted flow. PCI scope and card data handling are critical. Do not proxy, store or log PAN/CVV unless the merchant environment, acquirer arrangement and PCI DSS scope explicitly permit it. Prefer DOKU-hosted or tokenized capture.

DOKU has separate documentation for card refunds, tokenization, 3DS/MPI-forward-message custom signature behavior and Mastercard ABU (PCI DSS merchants only).

## Paylater, digital banking and convenience store

Non-SNAP docs list Akulaku, Kredivo, Indodana, Jenius Pay, Alfa Group and Indomaret. These payment methods have their own user redirect/instruction, expiry, notification and status behavior.

## Rust implementation strategy

Use the generic signed transport only after copying the precise channel-specific schema from its official page. Then introduce typed structs for stable contracts and fixture tests. Keep the following in merchant storage: internal order ID, DOKU reference, invoice number, channel, amount/currency, expiry, current status, raw event ID and timestamps.

## Sources

- [SNAP Virtual Account](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account)
- [SNAP QRIS](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/qris)
- [SNAP e-Wallet](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/e-wallet)
- [SNAP Direct Debit](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/direct-debit)
- [Non-SNAP Card](https://developers.doku.com/accept-payments/direct-api/non-snap/card)
- [Non-SNAP e-Wallet](https://developers.doku.com/accept-payments/direct-api/non-snap/e-wallet)
- [Non-SNAP Paylater](https://developers.doku.com/accept-payments/direct-api/non-snap/paylater)
- [Non-SNAP Digital Banking](https://developers.doku.com/accept-payments/direct-api/non-snap/digital-banking)
- [Non-SNAP Convenience Store](https://developers.doku.com/accept-payments/direct-api/non-snap/convenience-store)

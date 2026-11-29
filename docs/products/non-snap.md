# Non-SNAP provider integrations

The current developer index groups these products under Direct API Non-SNAP. This guide extracts Alfa Group Online-to-Offline (O2O) and records other provider families whose schemas still need extraction.

## Non-SNAP request signature

Source: https://developers.doku.com/get-started-with-doku-api/signature-component/non-snap/signature-component-from-request-header.md

Common headers:
- Client-Id: merchant Client ID.
- Request-Id: unique random string, max 128 for Alfa O2O.
- Request-Timestamp: UTC ISO8601 UTC+0 in the Alfa guide.
- Signature: HMACSHA256= Base64 signature.
- Digest for POST where required by the general Non-SNAP signature contract.

Verify response Signature where documented, using Response-Timestamp and exact raw response bytes:
https://developers.doku.com/get-started-with-doku-api/signature-component/non-snap/signature-componen-from-response-header.md

## Cards

Documented patterns include Payment Page, Host-to-Host, DOKU JS, Refund, Tokenization and Mastercard Automatic Billing Updater (ABU). ABU is documented for PCI DSS merchants only. A special custom-signature guide exists for selected MPI Forward Message merchants enrolled in CUSTOM_SIGNATURE_VALIDATION.

Sources:
- https://developers.doku.com/accept-payments/direct-api/non-snap/card.md
- https://developers.doku.com/accept-payments/direct-api/non-snap/card/payment-page-integration-guide.md
- https://developers.doku.com/accept-payments/direct-api/non-snap/card/host-to-host-integration-guide.md
- https://developers.doku.com/accept-payments/direct-api/non-snap/card/doku-js-integration-guide.md
- https://developers.doku.com/accept-payments/direct-api/non-snap/card/refund.md
- https://developers.doku.com/accept-payments/direct-api/non-snap/card/tokenization.md
- https://developers.doku.com/accept-payments/direct-api/non-snap/card/mastercard-automatic-billing-updater-abu-integration-guide.md

Card integrations require PCI scope assessment. Prefer hosted or tokenized capture. Never log PAN/CVV.

## Card Refund

The Non-SNAP Card Refund endpoint and lifecycle are extracted in the [Card Refund workflow](../workflows/non-snap-card-refund.md) and [quick reference](../ai/quickrefs/non-snap-card-refund.md). The refund record remains partial because acquirer-specific response variants and enabled merchant capabilities must still be confirmed.

## E-Wallet

The current Non-SNAP index lists OVO Push Payment and LinkAja:
- https://developers.doku.com/accept-payments/direct-api/non-snap/e-wallet/ovo-push-payment.md
- https://developers.doku.com/accept-payments/direct-api/non-snap/e-wallet/linkaja.md

Their individual endpoint contracts were not reliably retrieved in this source pass. Paths, request fields, redirects and callback models remain DISCOVERED, not SPEC_EXTRACTED.

## Paylater

Providers listed are Akulaku, Kredivo and Indodana:
- https://developers.doku.com/accept-payments/direct-api/non-snap/paylater/akulaku.md
- https://developers.doku.com/accept-payments/direct-api/non-snap/paylater/kredivo.md
- https://developers.doku.com/accept-payments/direct-api/non-snap/paylater/indodana.md

Their individual pages were not reliably retrievable. Do not assume shared endpoint paths, fields, approval lifecycle, redirects or callbacks. Mark provider contracts UNKNOWN until read.

## Digital Banking

Jenius Pay is listed:
https://developers.doku.com/accept-payments/direct-api/non-snap/digital-banking/jenius-pay.md

The detailed contract remains DISCOVERED / NOT EXTRACTED.

## Convenience Store / Online-to-Offline

See the focused [Alfa O2O operation guide](non-snap-alfa-o2o.md). The guide distinguishes DGPC, MGPC, DIPC and Indomaret discovery status.

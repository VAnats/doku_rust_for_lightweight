# Workflow: SNAP QRIS

## Merchant QR payment (B2B)

1. Confirm QRIS merchant registration, merchantId, terminalId and H2H channel ID.
2. Obtain B2B token using SNAP B2B token API.
3. Create unique partnerReferenceNo and daily-unique X-EXTERNAL-ID.
4. Generate QR using POST /snap-adapter/b2b/v1.0/qr/qr-mpm-generate.
5. Persist referenceNo, qrContent and validityPeriod.
6. Display QR to customer without modifying qrContent.
7. Receive notification and/or query using POST /snap-adapter/b2b/v1.0/qr/qr-mpm-query.
8. Mark paid only after verified status.
9. Refund through POST /snap-adapter/b2b/v1.0/qr/qr-mpm-refund only if issuer supports it.
10. Expire QR using POST /snap-adapter/b2b/v1.0/qr/qr-expire when supported/needed.

## Decode QR

For QRIS from another PJSP, use POST /snap-adapter/b2b/v1.0/qr/qr-mpm-decode with partnerReferenceNo, qrContent and scanTime. Inspect returned merchantInfos, transaction amount and fee.

## Pay on behalf / partner flow (B2B2C)

Use POST /snap-adapter/b2b2c/v1.0/qr/qr-mpm-payment. It requires B2B Authorization and Authorization-Customer with B2B2C token. Published schema excerpt is inconsistent; do not implement the body until confirmed.

Official source:
https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/qris.md
Simulator:
https://sandbox.doku.com/qris-simulator/

# SNAP Virtual Account — quick reference

**Protocol:** SNAP token acquisition and transaction signing are separate. The seven inspected bank pages BCA, BRI, Mandiri, BNI, Permata, CIMB and BSI confirm Create VA \`POST /virtual-accounts/bi-snap-va/v1.1/transfer-va/create-va\`, service code 27.

**Headers:** X-TIMESTAMP, X-SIGNATURE, X-PARTNER-ID, X-EXTERNAL-ID, CHANNEL-ID: H2H, Authorization: Bearer B2B token. Timestamp serialization is bank/operation-specific; BCA page shows local time with pattern yyyy-MM-ddTHH:mm:ssZ. Do not copy QRIS offset formatting blindly.

**Modes:** DGPC = DOKU generates VA; MGPC = merchant generates VA; DIPC = DOKU forwards acquirer inquiry to merchant's Inquiry URL. These have distinct lifecycle and merchant setup requirements.

**BCA-only extra operations:** Direct Inquiry service code 24, Delete VA and Update VA. Do not assume other banks expose identical operations. The BCA field model includes space-padded string identifiers and decimal-string amount fields; keep bank-specific models.

**Sources:** https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account.md and the exact bank source linked from the operation record.

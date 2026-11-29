# SNAP E-Wallet and Direct Debit — quick reference

**Protocol:** The currently inspected DANA, OVO and Allo guides use SNAP symmetric HMAC-SHA512. Keep B2B merchant token distinct from customer token.

- **DANA:** one-time payment without account binding; POST /direct-debit/core/v1/debit/payment-host-to-host; response returns webRedirectUrl; payment notification follows.
- **OVO:** tokenization/binding required before payment. SALE requires OTP/PIN per payment and webRedirectUrl; RECURRING uses consent at binding and has no per-payment redirect. Binding, balance, payment, refund and unbinding operations are distinct.
- **Allo Bank:** binding required; OTP/PIN for every payment; binding, balance, payment and refund endpoints are documented. Unbinding route is NEEDS_CONFIRMATION because the table and embedded OpenAPI reference conflict.

Provider request schemas are not interchangeable. Use the operation record and exact provider page; do not implement from this summary alone.

Sources:
- https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/e-wallet/dana.md
- https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/e-wallet/ovo.md
- https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/direct-debit/allo-bank-direct-debit.md

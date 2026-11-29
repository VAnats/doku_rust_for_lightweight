# Workflow: E-Wallet and Direct Debit

1. Select the exact provider.
2. Determine one-time, tokenized, account-binding or recurring mode.
3. Read the provider-specific page.
4. Determine B2B/B2B2C token prerequisites and customer authorization.
5. Register/bind account or obtain token only when that flow requires it.
6. Initiate payment using exact provider endpoint and schema.
7. Handle redirect/deep-link, OTP or PIN as documented.
8. Verify notification/status.
9. Implement unbind/cancel/refund/recurring controls only where documented.

Provider capabilities differ. For example, DOKU's current index says DANA supports one-time payment without account binding, OVO uses tokenization before one-time/recurring transactions, and Direct Debit banks have differing OTP and recurring models. Verify individual pages before coding.

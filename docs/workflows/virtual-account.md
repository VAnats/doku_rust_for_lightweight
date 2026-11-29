# Workflow: SNAP Virtual Account

1. Identify exact bank and supported VA mode.
2. Open that bank's dedicated DOKU page.
3. Extract create-payment-code path, service/channel code and request schema.
4. Confirm partnerServiceId, customerNo, virtualAccountNo, trxId, amount/currency, expiry and customer field constraints where present.
5. Obtain SNAP token using required token flow.
6. Create VA request with unique partner reference.
7. Persist VA number, DOKU reference and expiry.
8. Show bank-specific payment instructions.
9. Receive bank/DOKU notification and verify the documented signature.
10. Query status when required.
11. Reconcile expiry, duplicate notification and refund/cancel if supported.

Do not use one bank's field layout or path for another bank.

Starting index:
https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account.md

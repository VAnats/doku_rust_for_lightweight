# Workflow: refund and payout

## Refund

1. Identify originating product/channel.
2. Verify original payment is eligible and successful.
3. Verify refundable amount and prior refund totals.
4. Check issuer/channel support and required evidence/reason/approval code.
5. Authorize refund internally.
6. Use the channel-specific refund or separate Refund Service endpoint.
7. Persist refund reference and response.
8. Track asynchronous status and notification.
9. Reconcile the refund against original payment and settlement.

## Payout

1. Validate beneficiary/bank account using applicable service.
2. Check balance, limits and approval rules.
3. Create unique payout reference and transfer request.
4. Send through the exact payout product API.
5. Track status through notification and inquiry.
6. Reconcile balance and bank/settlement report.

Never reuse payment-create request schema or auth for Refund Service, Kirim DOKU or Domestic Payouts without exact official confirmation.

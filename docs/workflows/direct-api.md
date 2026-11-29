# Workflow: DOKU Direct API

1. Select the specific payment channel/provider.
2. Read its operation page and choose protocol.
3. Confirm activation, IDs, service code, channel code and credentials.
4. Obtain token if required.
5. Build endpoint-specific request types.
6. Serialize body once.
7. Generate exact signature and headers.
8. Send and verify response.
9. Persist identifiers and payment instructions.
10. Implement notification/inquiry/status and expiry.
11. Implement refund/cancel only if the channel page supports it.
12. Reconcile ambiguous outcomes.

Never assume all Direct API integrations use the same path, channel ID, service code or signature mode.

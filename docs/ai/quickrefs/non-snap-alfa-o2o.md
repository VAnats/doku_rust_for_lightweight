# Alfa Group O2O — quick reference

**Protocol:** Non-SNAP HMAC-SHA256. Use exact Request-Id, UTC Request-Timestamp, Request-Target and POST Digest. For callbacks, the signed target is the merchant's registered Inquiry URL or Notification URL.

**Three modes:**
- DGPC: POST /alfa-online-to-offline/v2/payment-code — DOKU generates payment code.
- MGPC: POST /alfa-online-to-offline/v2/merchant-payment-code — merchant provides code.
- DIPC: DOKU POSTs to merchant-configured Inquiry URL; merchant validates signature and returns signed inquiry decision.
- PATCH /alfa-online-to-offline/v2/payment-code — update or cancel; status DELETE cancels.

**Rules:** IDR Close Amount only; payment code/BIN are strings; MGPC and DIPC require DOKU BIN; register separate Sandbox and Production Inquiry URLs; DIPC inquiry is not the later payment notification. Alfa reusable_status has a source type discrepancy (table says number, examples use JSON boolean).

Do not copy Alfa's schema to Indomaret. Indomaret is Direct model only and its detailed schema remains DISCOVERED.

Source: https://developers.doku.com/accept-payments/direct-api/non-snap/convenience-store/alfa-group.md

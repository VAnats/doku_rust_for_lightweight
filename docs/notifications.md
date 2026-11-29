# DOKU notifications and webhooks

Use [the AI webhook playbook](ai/webhook-playbook.md), [payment lifecycle](ai/payment-lifecycle.md) and [workflow catalogue](workflows/README.md).

Notification processing must be product-specific. Verify signatures against raw bytes, check timestamp/replay rules, enforce idempotency, validate amount/currency/reference, and use the exact acknowledgement contract. A browser redirect is not proof of payment.

Official sources:
- https://developers.doku.com/get-started-with-doku-api/notification.md
- https://developers.doku.com/get-started-with-doku-api/notification/http-notification-sample-for-snap.md
- https://developers.doku.com/get-started-with-doku-api/notification/http-notification-sample-non-snap.md
- https://developers.doku.com/get-started-with-doku-api/notification/best-practice.md
- https://developers.doku.com/get-started-with-doku-api/notification/retry-notification.md

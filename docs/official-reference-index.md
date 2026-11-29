# Official DOKU documentation index

**Reference audit date:** 2026-11-29  
**Primary developer reference:** https://developers.doku.com/  
**Developer reference machine-readable index:** https://developers.doku.com/llms.txt  
**Current product / dashboard documentation:** https://docs.doku.com/  
**Current product documentation machine-readable index:** https://docs.doku.com/llms.txt

This file organizes the published DOKU references by engineering domain. The upstream llms.txt indexes are the authoritative exhaustive, continuously updated lists. Some pages are product/operator manuals rather than callable APIs. Archived pages are retained for migration context only; do not choose an archived flow for a new integration without DOKU confirmation.

## A. Developer API reference

### Getting started, authentication, notifications and operations

- [Get Started with DOKU API](https://developers.doku.com/get-started-with-doku-api)
- [User Registration](https://developers.doku.com/get-started-with-doku-api/user-registration)
- [Idempotency Request](https://developers.doku.com/get-started-with-doku-api/idempotency-request)
- [Notification](https://developers.doku.com/get-started-with-doku-api/notification)
- [Setup Notification URL](https://developers.doku.com/get-started-with-doku-api/notification/setup-notification-url)
- [HTTP Notification Sample for SNAP](https://developers.doku.com/get-started-with-doku-api/notification/http-notification-sample-for-snap)
- [HTTP Notification Sample - Non SNAP](https://developers.doku.com/get-started-with-doku-api/notification/http-notification-sample-non-snap)
- [Notification Best Practice](https://developers.doku.com/get-started-with-doku-api/notification/best-practice)
- [Retry Notification](https://developers.doku.com/get-started-with-doku-api/notification/retry-notification)
- [Override Notification URL](https://developers.doku.com/get-started-with-doku-api/notification/override-notification-url)
- [Signature Component](https://developers.doku.com/get-started-with-doku-api/signature-component)
- [Non-SNAP Signature Overview](https://developers.doku.com/get-started-with-doku-api/signature-component/non-snap)
- [Non-SNAP Request Header Signature](https://developers.doku.com/get-started-with-doku-api/signature-component/non-snap/signature-component-from-request-header)
- [Non-SNAP Response Header Signature](https://developers.doku.com/get-started-with-doku-api/signature-component/non-snap/signature-componen-from-response-header)
- [Signature from API GET Method](https://developers.doku.com/get-started-with-doku-api/signature-component/non-snap/signature-from-api-get-method)
- [Non-SNAP Sample Code](https://developers.doku.com/get-started-with-doku-api/signature-component/non-snap/sample-code)
- [SNAP Signature Overview](https://developers.doku.com/get-started-with-doku-api/signature-component/snap)
- [SNAP Symmetric Signature](https://developers.doku.com/get-started-with-doku-api/signature-component/snap/symmetric-signature)
- [SNAP Asymmetric Signature](https://developers.doku.com/get-started-with-doku-api/signature-component/snap/asymmetric-signature)
- [Response Code](https://developers.doku.com/get-started-with-doku-api/response-code)
- [HTTP Status and Case Code](https://developers.doku.com/get-started-with-doku-api/response-code/http-status-and-case-code)
- [Check Status API](https://developers.doku.com/get-started-with-doku-api/check-status-api)
- [Non-SNAP Check Status](https://developers.doku.com/get-started-with-doku-api/check-status-api/non-snap)
- [SNAP Check Status](https://developers.doku.com/get-started-with-doku-api/check-status-api/snap)
- [Retrieve Payment Credential](https://developers.doku.com/get-started-with-doku-api/retrieve-payment-credential)

### DOKU Checkout

- [DOKU Checkout](https://developers.doku.com/accept-payments/doku-checkout)
- [Checkout Integration Guide](https://developers.doku.com/accept-payments/doku-checkout/integration-guide)
- [Backend Integration](https://developers.doku.com/accept-payments/doku-checkout/integration-guide/backend-integration)
- [Frontend Integration](https://developers.doku.com/accept-payments/doku-checkout/integration-guide/frontend-integration)
- [Simulate Payment and Notification](https://developers.doku.com/accept-payments/doku-checkout/integration-guide/simulate-payment-and-notification)
- [Checkout Configuration](https://developers.doku.com/accept-payments/doku-checkout/configuration)
- [Supported Payment Methods](https://developers.doku.com/accept-payments/doku-checkout/configuration/supported-payment-methods)
- [Checkout Settings](https://developers.doku.com/accept-payments/doku-checkout/configuration/checkout-settings)
- [Collect Customer Information](https://developers.doku.com/accept-payments/doku-checkout/configuration/collect-customer-information)
- [Last Used Payment Channels](https://developers.doku.com/accept-payments/doku-checkout/configuration/last-used-payment-channels)
- [Order and Notification Handling](https://developers.doku.com/accept-payments/doku-checkout/order-and-notification-handling)
- [Automated Email Notifications](https://developers.doku.com/accept-payments/doku-checkout/order-and-notification-handling/automated-email-notifications)
- [Order Status for Checkout Page](https://developers.doku.com/accept-payments/doku-checkout/order-and-notification-handling/order-status-for-checkout-page)
- [Expired Notification](https://developers.doku.com/accept-payments/doku-checkout/order-and-notification-handling/expired-notification)
- [Recover Abandoned Cart](https://developers.doku.com/accept-payments/doku-checkout/order-and-notification-handling/recover-abandoned-cart)
- [Cancel Order API](https://developers.doku.com/accept-payments/doku-checkout/order-and-notification-handling/cancel-order-api)
- [Checkout Additional Features](https://developers.doku.com/accept-payments/doku-checkout/additional-feature)
- [Tokenization](https://developers.doku.com/accept-payments/doku-checkout/additional-feature/tokenization)
- [Google Pay](https://developers.doku.com/accept-payments/doku-checkout/additional-feature/google-pay-tm)
- [Google Pay Integration Guide](https://developers.doku.com/accept-payments/doku-checkout/additional-feature/google-pay-tm/integration-guide)
- [Google Pay Additional Information](https://developers.doku.com/accept-payments/doku-checkout/additional-feature/google-pay-tm/additional-feature-and-information)
- [Promo on Checkout Page](https://developers.doku.com/accept-payments/doku-checkout/additional-feature/promo-on-doku-checkout-page)
- [Track Campaign Source on Google Analytics](https://developers.doku.com/accept-payments/doku-checkout/additional-feature/track-campaign-source-on-google-analytics)

### Direct API - Non-SNAP

- [Direct API](https://developers.doku.com/accept-payments/direct-api)
- [Non-SNAP Overview](https://developers.doku.com/accept-payments/direct-api/non-snap)
- [Card](https://developers.doku.com/accept-payments/direct-api/non-snap/card)
- [Card Custom Signature for 3DS / Charge](https://developers.doku.com/accept-payments/direct-api/non-snap/card/custom-signature-generation-guide-for-check-3ds-and-charge-apis-mpi-forward-message-merchants)
- [Card Payment Page Integration](https://developers.doku.com/accept-payments/direct-api/non-snap/card/payment-page-integration-guide)
- [Card Host-to-Host Integration](https://developers.doku.com/accept-payments/direct-api/non-snap/card/host-to-host-integration-guide)
- [DOKU JS Integration](https://developers.doku.com/accept-payments/direct-api/non-snap/card/doku-js-integration-guide)
- [Card Refund](https://developers.doku.com/accept-payments/direct-api/non-snap/card/refund)
- [Card Tokenization](https://developers.doku.com/accept-payments/direct-api/non-snap/card/tokenization)
- [Mastercard Automatic Billing Updater](https://developers.doku.com/accept-payments/direct-api/non-snap/card/mastercard-automatic-billing-updater-abu-integration-guide)
- [Mastercard ABU Backend Integration](https://developers.doku.com/accept-payments/direct-api/non-snap/card/mastercard-automatic-billing-updater-abu-integration-guide/backend-integration)
- [e-Wallet](https://developers.doku.com/accept-payments/direct-api/non-snap/e-wallet)
- [e-Wallet Overview](https://developers.doku.com/accept-payments/direct-api/non-snap/e-wallet/overview)
- [OVO Push Payment](https://developers.doku.com/accept-payments/direct-api/non-snap/e-wallet/ovo-push-payment)
- [LinkAja](https://developers.doku.com/accept-payments/direct-api/non-snap/e-wallet/linkaja)
- [Paylater](https://developers.doku.com/accept-payments/direct-api/non-snap/paylater)
- [Akulaku](https://developers.doku.com/accept-payments/direct-api/non-snap/paylater/akulaku)
- [Kredivo](https://developers.doku.com/accept-payments/direct-api/non-snap/paylater/kredivo)
- [Indodana](https://developers.doku.com/accept-payments/direct-api/non-snap/paylater/indodana)
- [Digital Banking](https://developers.doku.com/accept-payments/direct-api/non-snap/digital-banking)
- [Jenius Pay](https://developers.doku.com/accept-payments/direct-api/non-snap/digital-banking/jenius-pay)
- [Convenience Store](https://developers.doku.com/accept-payments/direct-api/non-snap/convenience-store)
- [Alfa Group](https://developers.doku.com/accept-payments/direct-api/non-snap/convenience-store/alfa-group)
- [Indomaret](https://developers.doku.com/accept-payments/direct-api/non-snap/convenience-store/indomaret)

### Direct API - SNAP

- [SNAP Overview](https://developers.doku.com/accept-payments/direct-api/snap)
- [SNAP Integration Guide](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide)
- [Get Token API](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/get-token-api)
- [B2B Token](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/get-token-api/b2b)
- [B2B2C Token](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/get-token-api/b2b2c)
- [Virtual Account](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account)
- [BJB Virtual Account](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/bjb-virtual-account)
- [Sinarmas Virtual Account](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/sinarmas-virtual-account)
- [BCA Virtual Account](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/bca-virtual-account)
- [BRI Virtual Account](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/bri-virtual-account)
- [Mandiri Virtual Account](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/mandiri-virtual-account)
- [BNI Virtual Account](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/bni-virtual-account)
- [Permata Virtual Account](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/permata-virtual-account)
- [Danamon Virtual Account](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/danamon-virtual-account)
- [CIMB Virtual Account](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/cimb-virtual-account)
- [BSI Virtual Account](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/bsi-virtual-account)
- [BNC Virtual Account](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/bnc-virtual-account)
- [BTN Virtual Account](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/btn-virtual-account)
- [BSS Virtual Account](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/virtual-account/bss-virtual-account)
- [e-Wallet](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/e-wallet)
- [DANA](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/e-wallet/dana)
- [i.saku](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/e-wallet/i.saku)
- [OVO](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/e-wallet/ovo)
- [ShopeePay](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/e-wallet/shopeepay)
- [Direct Debit](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/direct-debit)
- [Allo Bank Direct Debit](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/direct-debit/allo-bank-direct-debit)
- [BRI Direct Debit](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/direct-debit/bri-direct-debit)
- [CIMB Direct Debit](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/direct-debit/cimb-direct-debit)
- [Mandiri Direct Debit](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/direct-debit/mandiri-direct-debit)
- [KKI CPTS](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/kartu-kredit-indonesia-cepat-secure-kki-cpts)
- [KKI CPTS Host-to-Host](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/kartu-kredit-indonesia-cepat-secure-kki-cpts/host-to-host-integration)
- [SNAP QRIS](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide/qris)

### Other developer API families

- [DOKU MCP Server](https://developers.doku.com/accept-payments/doku-mcp-server)
- [Finance and Settlement](https://developers.doku.com/accept-payments/finance-and-settlement)
- [Split Settlement](https://developers.doku.com/accept-payments/finance-and-settlement/split-settlement)
- [Custom Settlement Report](https://developers.doku.com/accept-payments/finance-and-settlement/custom-settlement-report)
- [Hold and Release Settlement](https://developers.doku.com/accept-payments/finance-and-settlement/hold-and-release-settlement)
- [Bulk Registration Bank](https://developers.doku.com/accept-payments/finance-and-settlement/bulk-registration-bank)
- [Postman Collection](https://developers.doku.com/developer-kit/postman-collection)
- [Libraries and SDK](https://developers.doku.com/developer-kit/libraries-and-sdk)
- [AI Agent Toolkit](https://developers.doku.com/developer-kit/ai-agent-toolkit)
- [Sub Account](https://developers.doku.com/wallet-as-a-service/sub-account)
- [Sub Account V1](https://developers.doku.com/wallet-as-a-service/sub-account/sub-account-v1)
- [Sub Account V2](https://developers.doku.com/wallet-as-a-service/sub-account/sub-account-v2)
- [Sub Account V2 Integration Guide](https://developers.doku.com/wallet-as-a-service/sub-account/sub-account-v2/integration-guide)
- [Embedded Wallet](https://developers.doku.com/wallet-as-a-service/embedded-wallet)
- [Partner API](https://developers.doku.com/partnership/partner-api)
- [Check Requirements API](https://developers.doku.com/partnership/partner-api/check-requirements-api)
- [Generate Token API](https://developers.doku.com/partnership/partner-api/generate-token-api)
- [Upload File API](https://developers.doku.com/partnership/partner-api/upload-file-api)
- [Business Registration API](https://developers.doku.com/partnership/partner-api/business-registration-api)
- [Create Business Lite API](https://developers.doku.com/partnership/partner-api/create-business-lite-api)
- [Get Business Data API](https://developers.doku.com/partnership/partner-api/get-business-data-api)
- [Kirim DOKU](https://developers.doku.com/payout/kirim-doku)
- [Kirim DOKU Account Inquiry](https://developers.doku.com/payout/kirim-doku/account-inquiry)
- [Kirim DOKU Balance Inquiry](https://developers.doku.com/payout/kirim-doku/balance-inquiry)
- [Kirim DOKU Transfer Bank](https://developers.doku.com/payout/kirim-doku/transfer-bank)
- [Kirim DOKU Check Status](https://developers.doku.com/payout/kirim-doku/check-status)
- [Kirim DOKU Unpaid Notification](https://developers.doku.com/payout/kirim-doku/unpaid-notification)
- [Kirim DOKU Refund Notification](https://developers.doku.com/payout/kirim-doku/refund-notification)
- [Payout Link](https://developers.doku.com/payout/payout-link)
- [Refund Service](https://developers.doku.com/payout/refund-service)
- [Refund Service Health Check](https://developers.doku.com/payout/refund-service/health-check)
- [Initiate Refund](https://developers.doku.com/payout/refund-service/initiate-refund)
- [Check Status Refund](https://developers.doku.com/payout/refund-service/check-status-refund)
- [Void](https://developers.doku.com/payout/refund-service/void)
- [Refund Service Notify](https://developers.doku.com/payout/refund-service/notify)
- [Account Billing](https://developers.doku.com/flexibill/account-billing)
- [Account Billing Batch Upload](https://developers.doku.com/flexibill/account-billing/batch-upload)
- [Billing Recurring Registration](https://developers.doku.com/flexibill/account-billing/billing-recurring-registration)
- [DOKU Biller](https://developers.doku.com/flexibill/doku-biller)
- [DOKU Biller Response Code](https://developers.doku.com/flexibill/doku-biller/response-code)
- [Subscription and Billing](https://developers.doku.com/flexibill/subscription-and-billing)
- [Subscription and Billing Authentication](https://developers.doku.com/flexibill/subscription-and-billing/authentication)
- [Generate Bill](https://developers.doku.com/flexibill/subscription-and-billing/generate-bill)
- [Create Subscription](https://developers.doku.com/flexibill/subscription-and-billing/create-subscription)
- [Inquiry Bill](https://developers.doku.com/flexibill/subscription-and-billing/inquiry-bill)
- [Subscription Webhook Payload](https://developers.doku.com/flexibill/subscription-and-billing/webhook-payload)
- [Send WhatsApp Message](https://developers.doku.com/paychat-api/send-whatsapp-message)

### Archived / legacy API guides

Treat these pages as migration references, not default recommendations for new integrations.

- [Archived Non-SNAP](https://developers.doku.com/archive/non-snap)
- [Tokenization V1](https://developers.doku.com/archive/non-snap/tokenization-v1)
- [Archived e-Wallet](https://developers.doku.com/archive/non-snap/e-wallet)
- [DOKU e-Wallet](https://developers.doku.com/archive/non-snap/e-wallet/doku-e-wallet)
- [OVO Recurring](https://developers.doku.com/archive/non-snap/e-wallet/ovo-recurring)
- [OVO Open API](https://developers.doku.com/archive/non-snap/e-wallet/ovo-open-api)
- [Archived QRIS](https://developers.doku.com/archive/non-snap/qris)
- [Notify QRIS](https://developers.doku.com/archive/non-snap/qris/notify-qris)
- [Archived Cards](https://developers.doku.com/archive/non-snap/cards)
- [DOKU JS Integration Guide v1.0.4](https://developers.doku.com/archive/non-snap/cards/doku-js-integration-guide-v-1-0-4)
- [Archived SNAP](https://developers.doku.com/archive/snap)
- [Archived Virtual Account](https://developers.doku.com/archive/snap/virtual-account)
- [BCA VA v1.0](https://developers.doku.com/archive/snap/virtual-account/bca-v1.0)
- [BRI VA v1.0](https://developers.doku.com/archive/snap/virtual-account/bri-v1.0)
- [BNI VA v1.0](https://developers.doku.com/archive/snap/virtual-account/bni-v1.0)
- [BNC VA v1.0](https://developers.doku.com/archive/snap/virtual-account/bnc-v1.0)
- [Mandiri VA v1.0](https://developers.doku.com/archive/snap/virtual-account/mandiri-v1.0)
- [BTN VA v1.0](https://developers.doku.com/archive/snap/virtual-account/btn-v1.0)
- [Permata VA v1.0](https://developers.doku.com/archive/snap/virtual-account/permata-v1.0)
- [Danamon VA](https://developers.doku.com/archive/snap/virtual-account/danamon-virtual-account)
- [Archived e-Wallet SNAP](https://developers.doku.com/archive/snap/e-wallet)
- [OVO Open API SNAP](https://developers.doku.com/archive/snap/e-wallet/ovo-open-api)
- [DANA SNAP archive](https://developers.doku.com/archive/snap/e-wallet/dana)
- [ShopeePay SNAP archive](https://developers.doku.com/archive/snap/e-wallet/shopeepay)
- [Archived Direct Debit](https://developers.doku.com/archive/snap/direct-debit)
- [CIMB Direct Debit archive](https://developers.doku.com/archive/snap/direct-debit/cimb-direct-debit)
- [BRI Direct Debit archive](https://developers.doku.com/archive/snap/direct-debit/bri-direct-debit)
- [AlloBank Direct Debit archive](https://developers.doku.com/archive/snap/direct-debit/allobank)
- [Mandiri Direct Debit archive](https://developers.doku.com/archive/snap/direct-debit/mandiri-direct-debit)

## B. Current DOKU Docs product and dashboard documentation

The new DOKU Docs portal includes account setup, merchant operations, no-integration products, web/mobile integrations, plugins, payment-method operations, subscription/billing, payouts, wallet services and product changes. This section points to the main documentation paths; the upstream index contains every nested article and current product update.

### Account, onboarding and merchant operations

- [Introduction](https://docs.doku.com/introduction)
- [Create Account](https://docs.doku.com/get-started/create-account)
- [Activate Business](https://docs.doku.com/get-started/activate-business)
- [Business Account - Indonesia](https://docs.doku.com/get-started/activate-business/business-account)
- [Business Account - Malaysia](https://docs.doku.com/get-started/activate-business/business-account-1)
- [Manage Business](https://docs.doku.com/get-started/manage-business)
- [Resubmit Rejected Data](https://docs.doku.com/get-started/manage-business/resubmit-rejected-data)
- [Manage Team Members](https://docs.doku.com/get-started/manage-business/manage-team-members)
- [Activate Services](https://docs.doku.com/get-started/manage-business/activate-services)
- [Manage Payment Methods](https://docs.doku.com/get-started/manage-business/manage-payment-methods)
- [Set Up Integration](https://docs.doku.com/get-started/manage-business/set-up-integration)
- [Webhook / Payment Notification](https://docs.doku.com/get-started/manage-business/set-up-integration/webhook-payment-notification)
- [Simulate Transactions](https://docs.doku.com/get-started/manage-business/set-up-integration/simulate-transactions)
- [Manage Finances](https://docs.doku.com/get-started/manage-business/manage-finances)
- [Custom Settlement](https://docs.doku.com/get-started/manage-business/manage-finances/custom-settlement)
- [Split Settlement](https://docs.doku.com/get-started/manage-business/manage-finances/custom-settlement/split-settlement)
- [Hold and Release](https://docs.doku.com/get-started/manage-business/manage-finances/custom-settlement/hold-and-release)
- [Custom Report](https://docs.doku.com/get-started/manage-business/manage-finances/custom-settlement/custom-report)
- [Refund](https://docs.doku.com/get-started/manage-business/manage-finances/refund)
- [Dispute](https://docs.doku.com/get-started/manage-business/manage-finances/dispute)
- [Manage Reports](https://docs.doku.com/get-started/manage-business/manage-reports)
- [Analytics](https://docs.doku.com/get-started/manage-business/manage-reports/analytics)
- [Transaction Report](https://docs.doku.com/get-started/manage-business/manage-reports/transaction-report)
- [Settlement Report](https://docs.doku.com/get-started/manage-business/manage-reports/settlement-report)
- [Manage Operations](https://docs.doku.com/get-started/manage-business/manage-operations)
- [Manage Customers](https://docs.doku.com/get-started/manage-business/manage-customers)
- [Set Up a Promo](https://docs.doku.com/get-started/manage-business/set-up-a-promo)
- [Manage Multiple Brands](https://docs.doku.com/get-started/manage-business/manage-multiple-brands)
- [Update Business Data](https://docs.doku.com/get-started/manage-business/update-business-data)
- [Manage User Account](https://docs.doku.com/get-started/manage-user-account)
- [Change Password](https://docs.doku.com/get-started/manage-user-account/change-password)
- [Enable 2-Step Verification](https://docs.doku.com/get-started/manage-user-account/enable-2-step-verification)
- [Supported Products by Region](https://docs.doku.com/get-started/supported-products-by-region)

### No-integration payment products

- [No-Integration Products](https://docs.doku.com/accept-payments/no-integration-products)
- [Payment Link](https://docs.doku.com/accept-payments/no-integration-products/payment-link)
- [Create Payment Link](https://docs.doku.com/accept-payments/no-integration-products/payment-link/create-payment-link)
- [Manage Payment Link](https://docs.doku.com/accept-payments/no-integration-products/payment-link/manage-payment-link)
- [Customize Payment Link Checkout](https://docs.doku.com/accept-payments/no-integration-products/payment-link/customize-checkout-page)
- [Digital Catalog](https://docs.doku.com/accept-payments/no-integration-products/digital-catalog)
- [Manage Catalog](https://docs.doku.com/accept-payments/no-integration-products/digital-catalog/manage-catalog)
- [Manage Items](https://docs.doku.com/accept-payments/no-integration-products/digital-catalog/manage-items)
- [Place an Order](https://docs.doku.com/accept-payments/no-integration-products/digital-catalog/place-an-order)
- [Manage Orders](https://docs.doku.com/accept-payments/no-integration-products/digital-catalog/manage-orders)
- [Customer Static VA](https://docs.doku.com/accept-payments/no-integration-products/customer-static-va)
- [QRIS](https://docs.doku.com/accept-payments/no-integration-products/qris)
- [Virtual Terminal](https://docs.doku.com/accept-payments/no-integration-products/virtual-terminal)

### Integration choices and payment methods

- [Integration Tools](https://docs.doku.com/accept-payments/integration-tools)
- [DOKU Checkout](https://docs.doku.com/accept-payments/integration-tools/doku-checkout)
- [Customize Checkout Page](https://docs.doku.com/accept-payments/integration-tools/doku-checkout/customize-checkout-page)
- [Configure Notifications](https://docs.doku.com/accept-payments/integration-tools/doku-checkout/configure-notifications)
- [Manage Checkout Orders](https://docs.doku.com/accept-payments/integration-tools/doku-checkout/manage-checkout-orders)
- [Direct API](https://docs.doku.com/accept-payments/integration-tools/direct-api)
- [e-Commerce and Plugins](https://docs.doku.com/accept-payments/integration-tools/e-commerce-and-plugins)
- [Shopify](https://docs.doku.com/accept-payments/integration-tools/e-commerce-and-plugins/shopify)
- [WooCommerce](https://docs.doku.com/accept-payments/integration-tools/e-commerce-and-plugins/woocommerce-wordpress)
- [Adobe Commerce / Magento](https://docs.doku.com/accept-payments/integration-tools/e-commerce-and-plugins/adobe-commerce-magento)
- [EasyStore](https://docs.doku.com/accept-payments/integration-tools/e-commerce-and-plugins/easystore)
- [SDKs and Libraries](https://docs.doku.com/accept-payments/integration-tools/sdks-and-libraries)
- [DOKU MCP Server](https://docs.doku.com/accept-payments/integration-tools/doku-mcp-server)
- [AI Agent Toolkit](https://docs.doku.com/accept-payments/integration-tools/ai-agent-toolkit)
- [Payment Methods](https://docs.doku.com/accept-payments/payment-methods)
- [Requirements and Limitations - Indonesia](https://docs.doku.com/accept-payments/payment-methods/requirements-and-limitations)
- [Requirements and Limitations - Malaysia](https://docs.doku.com/accept-payments/payment-methods/requirements-and-limitations-1)

### Finance and recurring products

- [Finance and Settlement](https://docs.doku.com/accept-payments/finance-and-settlement)
- [Settlement Time](https://docs.doku.com/accept-payments/finance-and-settlement/settlement-time)
- [Pricing and Fees](https://docs.doku.com/accept-payments/finance-and-settlement/pricing-and-fees)
- [Refund and Chargeback](https://docs.doku.com/accept-payments/finance-and-settlement/refund-and-chargeback)
- [Promo Engine](https://docs.doku.com/accept-payments/promo-engine)
- [FlexiBill](https://docs.doku.com/subscription-and-billing/flexibill)
- [FlexiBill Activation](https://docs.doku.com/subscription-and-billing/flexibill/activation)
- [Subscriptions and Billing](https://docs.doku.com/subscription-and-billing/flexibill/subscription-and-billing)
- [Billing](https://docs.doku.com/subscription-and-billing/flexibill/subscription-and-billing/billing)
- [Create Bulk Subscription](https://docs.doku.com/subscription-and-billing/flexibill/subscription-and-billing/billing/create-bulk-subscription)
- [WhatsApp Portal for Subscription](https://docs.doku.com/subscription-and-billing/flexibill/subscription-and-billing/billing/whatsapp-portal-for-subscription)
- [View Subscription Billing](https://docs.doku.com/subscription-and-billing/flexibill/subscription-and-billing/billing/view-subscription-billing)
- [Subscriptions](https://docs.doku.com/subscription-and-billing/flexibill/subscription-and-billing/subscriptions)
- [Collection and Plan](https://docs.doku.com/subscription-and-billing/flexibill/subscription-and-billing/subscriptions/collection-and-plan)
- [Create Subscription - Merchant Initiate](https://docs.doku.com/subscription-and-billing/flexibill/subscription-and-billing/subscriptions/create-subscription-merchant-initiate)
- [Create Subscription - Customer Initiate](https://docs.doku.com/subscription-and-billing/flexibill/subscription-and-billing/subscriptions/create-subscription-customer-initiate)
- [View Subscription Detail](https://docs.doku.com/subscription-and-billing/flexibill/subscription-and-billing/subscriptions/view-subscription-detail)
- [Cancel Subscription](https://docs.doku.com/subscription-and-billing/flexibill/subscription-and-billing/subscriptions/cancel-subscription)
- [FlexiBill Webhook](https://docs.doku.com/subscription-and-billing/flexibill/subscription-and-billing/system-preferences/webhook)
- [Invoice and Receipt](https://docs.doku.com/subscription-and-billing/flexibill/invoice-and-receipt)
- [PayChat](https://docs.doku.com/subscription-and-billing/paychat)
- [WhatsApp Business](https://docs.doku.com/subscription-and-billing/paychat/whatsapp-business-waba)
- [Accept Order](https://docs.doku.com/subscription-and-billing/paychat/accept-order)
- [Activate and Create Event](https://docs.doku.com/subscription-and-billing/paychat/accept-order/activate-and-create-event)
- [Manage Event](https://docs.doku.com/subscription-and-billing/paychat/accept-order/manage-event)
- [Bill Broadcast](https://docs.doku.com/subscription-and-billing/paychat/bill-broadcast)

### Payouts, wallet and additional resources

- [Domestic Payouts](https://docs.doku.com/payouts/domestic-payouts)
- [Bank Account Validation](https://docs.doku.com/payouts/domestic-payouts/bank-account-validation)
- [List of Banks](https://docs.doku.com/payouts/domestic-payouts/list-of-banks)
- [List of e-Wallets](https://docs.doku.com/payouts/domestic-payouts/list-of-e-wallets)
- [List of Virtual Accounts](https://docs.doku.com/payouts/domestic-payouts/list-of-virtual-accounts)
- [Refund Service](https://docs.doku.com/payouts/refund-service)
- [Cash Out](https://docs.doku.com/payouts/cash-out)
- [Embedded Wallet](https://docs.doku.com/wallet-as-a-service/embedded-wallet)
- [Sub Account](https://docs.doku.com/wallet-as-a-service/sub-account)
- [Account Management](https://docs.doku.com/wallet-as-a-service/sub-account/account-management)
- [Collect and Route](https://docs.doku.com/wallet-as-a-service/sub-account/collect-and-route)
- [Deposit System](https://docs.doku.com/wallet-as-a-service/sub-account/deposit-system)
- [Fund Oversight](https://docs.doku.com/wallet-as-a-service/sub-account/fund-oversight)
- [Dashboard and Reports](https://docs.doku.com/wallet-as-a-service/sub-account/dashboard-and-reports)
- [Licenses](https://docs.doku.com/security/licenses)
- [PCI DSS Compliance](https://docs.doku.com/security/licenses/pci-dss-compliance)
- [Glossary](https://docs.doku.com/miscellaneous/glossary)
- [MCC Reference](https://docs.doku.com/miscellaneous/mcc-reference)
- [SNAP Migration](https://docs.doku.com/miscellaneous/snap-migration)
- [Contact Support](https://docs.doku.com/miscellaneous/contact-support)

## C. Product updates and change monitoring

DOKU publishes product updates and effective dates in the current documentation portal. Before releasing an integration change, review the [Product Updates index](https://docs.doku.com/) and the upstream [docs.doku.com/llms.txt](https://docs.doku.com/llms.txt). Changes with effective dates after the current deployment date must be assessed before rollout.

Notable product areas to monitor include:
- Payment Link currency conversion and dynamic currency conversion;
- Embedded Wallet auth-capture;
- Shopify fee deduction, onboarding and integration;
- QRIS MDR and processing fee changes;
- QRIS cross-border expansion;
- Customer Static VA enhancements;
- new VA banks;
- Sub Account V2 ledger, collect/route, deposit and fund-oversight changes;
- FlexiBill version changes;
- Checkout notification, customer-data and last-used-channel changes;
- PayChat and DOKU MCP Server updates.

## D. Rust implementation mapping

| Official reference domain | Local guide | Initial crate status |
|---|---|---|
| API keys, signatures, tokens | [Authentication](authentication-signatures.md) | Non-SNAP and SNAP signing implemented |
| Hosted payment page | [Checkout](checkout.md) | Checkout create-payment helper |
| Direct API | [Direct API](direct-api.md) | Generic signed transports |
| Bank/e-wallet/card channels | [Payment channels](payment-channels.md) | Protocol foundation; endpoint models pending |
| Webhook and status | [Notifications](notifications.md) | Signature helpers; orchestration pending |
| Refund/payout/settlement | [Refund and treasury](refund-payout-settlement.md) | Reference only |
| Recurring billing/PayChat | [Billing and platforms](billing-wallet-partner.md) | Reference only |
| MCP | [MCP Server](mcp-server.md) | Separate integration surface |

The upstream documentation indexes are authoritative for page additions, changed paths and removed/archived content.


## E. Product updates and effective-date watchlist

See [current-product-changes.md](ai/current-product-changes.md) and machine-readable [product-updates.yml](../catalog/product-updates.yml).

- https://docs.doku.com/changelog/november-2026/payment-link-currency-conversion-estimate-cce.md
- https://docs.doku.com/changelog/november-2026/embedded-wallet-auth-capture-payment.md
- https://docs.doku.com/changelog/november-2026/shopify-automatic-platform-fee-deduction.md
- https://docs.doku.com/changelog/october-2026/shopify-onboarding-and-integration.md
- https://docs.doku.com/changelog/october-2026/qris-mdr-and-processing-fee-updates.md
- https://docs.doku.com/changelog/september-2026/introducing-doku-by-antom.md
- https://docs.doku.com/changelog/september-2026/mobile-checkout-sdk.md
- https://docs.doku.com/changelog/september-2026/sub-account-v2-unified-ledger.md
- https://docs.doku.com/changelog/august-2026/payment-link-dynamic-currency-conversion.md
- https://docs.doku.com/changelog/july-2026/customer-static-va-enhancements.md
- https://docs.doku.com/changelog/july-2026/new-payment-method-va-bank-bjb-and-bank-sinarmas.md
- https://docs.doku.com/changelog/july-2026/refund-services-whatsapp-channel.md
- https://docs.doku.com/changelog/july-2026/new-tools-ai-agent-toolkit.md
- https://docs.doku.com/changelog/july-2026/sub-account-v2-collect-and-route.md
- https://docs.doku.com/changelog/july-2026/sub-account-v2-fund-oversight.md
- https://docs.doku.com/changelog/july-2026/sub-account-v2-deposit-system.md
- https://docs.doku.com/changelog/june-2026/digital-catalog-custom-field-per-product.md
- https://docs.doku.com/changelog/march-2026/flexibill-v1.1.0.md
- https://docs.doku.com/changelog/february-2026/new-product-flexibill.md
- https://docs.doku.com/changelog/january-2026/checkout-retry-payment-for-ovo.md

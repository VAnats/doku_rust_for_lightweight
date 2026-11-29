# DOKU e-commerce plugins, mobile integrations and SDKs

These integration surfaces may be relevant even when the target application is Rust. Distinguish the backend API from a web/mobile SDK or commerce plugin.

## Commerce plugins

Current DOKU Docs index includes:
- Shopify
- WooCommerce
- Adobe Commerce / Magento
- EasyStore

Main source:
https://docs.doku.com/accept-payments/integration-tools/e-commerce-and-plugins.md

The platform plugin may own Checkout initialization, order status mapping and webhook setup. A custom Rust backend may still be responsible for order creation, server-side verification and fulfilment. Read the specific plugin guide before proposing a duplicate integration.

## Mobile Checkout SDK

The DOKU Docs product updates index lists a Mobile Checkout SDK update in September 2026. It is a separate mobile-client integration surface, not a Rust server-side library. Confirm supported platforms, versions and backend responsibilities in the current SDK page.

Source index:
https://docs.doku.com/llms.txt

## SDK and library directory

Official developer reference:
https://developers.doku.com/developer-kit/libraries-and-sdk.md

The listed official server SDKs do not include Rust in the current directory. This repository is an unofficial AI-facing Rust implementation reference. Do not claim DOKU endorsement or compatibility until tested and approved.

## AI implementation guidance

When a user has a plugin or mobile SDK already:
1. Identify which responsibilities the SDK/plugin handles.
2. Avoid generating duplicate Checkout/payment actions.
3. Preserve backend authority for payment status and fulfilment.
4. Validate server-side notification and status independently.
5. Keep plugin/mobile product behavior separate from custom Direct API code.

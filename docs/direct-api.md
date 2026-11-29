# Direct API: SNAP and Non-SNAP

Direct API is appropriate when the merchant owns the payment experience and must integrate payment channels individually. DOKU documents both Non-SNAP and SNAP families; choose the family required for the specific product/acquirer.

## Non-SNAP

The Non-SNAP protocol commonly uses Client ID, request ID, UTC request timestamp, request target, POST body digest and HMAC-SHA256 signature. It is used by some older/direct channel integrations and must follow the endpoint's page for its exact request/response schema.

The generic Rust operation is:

~~~rust
use reqwest::Method;

let response: serde_json::Value = client
    .non_snap_request(
        Method::POST,
        "/documented/endpoint/path",
        Some(&request_payload),
    )
    .await?;
~~~

Replace the placeholder path and payload with the values for a currently enabled DOKU endpoint. A channel-specific endpoint may require special fields or headers not represented by a generic body.

## SNAP

SNAP is the standardized API architecture described in DOKU's integration guide. The common flow is:

1. Obtain an access token with the B2B token API.
2. Create a transaction with the correct SNAP endpoint and service headers.
3. Receive and verify notifications.
4. Query status where required.
5. Perform a refund/cancellation operation only when the method supports it.

Rust entry points:
- DokuClient::snap_get_b2b_token
- DokuClient::snap_request
- signature::sign_snap_b2b_token
- signature::sign_snap

## Endpoint families in the official developer reference

### Non-SNAP

- Card: Payment Page, Host-to-Host, DOKU JS, refund, tokenization and Mastercard ABU.
- e-Wallet: overview, OVO Push Payment and LinkAja.
- Paylater: Akulaku, Kredivo and Indodana.
- Digital Banking: Jenius Pay.
- Convenience Store: Alfa Group and Indomaret.

### SNAP

- Get Token B2B and B2B2C.
- Virtual Account: BJB, Sinarmas, BCA, BRI, Mandiri, BNI, Permata, Danamon, CIMB, BSI, BNC, BTN and BSS.
- e-Wallet: DANA, i.saku, OVO and ShopeePay.
- Direct Debit: Allo Bank, BRI, CIMB and Mandiri.
- QRIS: generate, query, refund, decode, payment and cancel.
- KKI CPTS: Host-to-Host integration.

The list is the documentation coverage map, not a statement that all endpoints share identical paths or headers. Use each provider page for the actual path, service/channel code, request model, response, callback, expiry and supported features.

## Check Status

DOKU publishes separate Non-SNAP and SNAP Check Status API guides. Follow the correct path for the product and do not poll earlier than the interval specified by DOKU. The current SNAP documentation instructs merchants to check status after the documented delay (for some payment flows, after 60 seconds following payment completion).

## Sources

- [Direct API overview](https://developers.doku.com/accept-payments/direct-api)
- [SNAP integration guide](https://developers.doku.com/accept-payments/direct-api/snap/integration-guide)
- [Check Status API](https://developers.doku.com/get-started-with-doku-api/check-status-api)
- [SNAP Check Status](https://developers.doku.com/get-started-with-doku-api/check-status-api/snap)

# DOKU MCP Server

The DOKU MCP Server exposes DOKU payment capabilities to AI agents through the Model Context Protocol. It is a separate integration surface from this Rust REST client.

## Separate credential boundary

Do not mix these credential types:

| Credential | Purpose |
|---|---|
| Client ID + Secret Key | Merchant REST API authentication and signatures |
| RSA private key | SNAP B2B token signature |
| SNAP access token | Bearer authorization for SNAP transactions |
| DOKU MCP API Key | Authorization to DOKU's MCP Server |
| MCP Client-Id header | MCP merchant identification as specified by the DOKU MCP guide |

The MCP Server's API key format and provisioning flow are not the same as the REST API's HMAC request signature. Obtain the correct MCP key and permission scope from DOKU, then use the current MCP setup guide.

## MCP endpoint

DOKU documents a hosted MCP endpoint. The sandbox endpoint used in an integration test is:

~~~text
https://api-sandbox.doku.com/doku-mcp-server/mcp
~~~

Use the current DOKU MCP documentation to confirm endpoint, transport, required headers, API-key encoding and tools available to the merchant. Do not assume that tools exposed by MCP correspond one-to-one to a stable public REST endpoint.

## Safe agent workflows

- Start with read-only discovery (for example, list payment methods) and inspect each tool's input/output contract.
- Use explicit sandbox credentials and verify the environment.
- Require human confirmation for payment initiation, refund, payout and other money-moving actions.
- Keep secrets in the MCP host's secret/config store; never place them in chat, logs or source control.
- Treat tool output and customer-provided values as untrusted input.
- Do not claim a payment is complete without verifying DOKU's transaction status and/or signed notification.

## Why this is a separate crate concern

The current Rust crate implements DOKU REST signing and request primitives. It does not implement an MCP client or proxy. A future integration could expose Rust wrappers as local MCP tools, but that should be a separate crate/module with its own transport and authorization tests.

## Source

- [DOKU MCP Server - developer API reference](https://developers.doku.com/accept-payments/doku-mcp-server)
- [DOKU MCP Server - product documentation](https://docs.doku.com/accept-payments/integration-tools/doku-mcp-server)

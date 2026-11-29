# DOKU MCP Server - AI integration surface

DOKU MCP Server exposes DOKU capabilities to AI tools through Model Context Protocol. It is not the same surface as the DOKU REST API and this repository does not assume MCP tools map one-to-one to REST endpoints.

Developer source:
https://developers.doku.com/accept-payments/doku-mcp-server.md

Product source:
https://docs.doku.com/accept-payments/integration-tools/doku-mcp-server.md

## Credential boundary

Do not interchange:
- REST Client ID and Secret Key;
- SNAP RSA private key;
- SNAP access token;
- DOKU MCP API Key;
- MCP Client-Id or other MCP-specific headers.

The MCP key is provisioned and authorized under the MCP product's own rules. Read the current guide to confirm exact environment, transport, required headers and scopes.

## Safe agent actions

- Start with read-only tools such as payment-method discovery.
- Inspect tool schemas and merchant permission scopes before calling them.
- Require human approval for create payment, refund, payout or other money movement.
- Never expose MCP keys or access tokens to prompts/logs/source control.
- Treat tool results as untrusted until cross-checked with payment status and verified notification.
- Keep Sandbox/Production endpoint and keys separate.

## Rust relation

A Rust application can be an MCP client or expose its own local MCP server, but that is separate from building a DOKU REST HTTP client. Keep transport, auth and tool schema isolated from Non-SNAP/SNAP signing.


## Observed Sandbox discovery snapshot

On 2026-11-29, a DOKU Sandbox MCP connection was successfully established in the maintainer's environment and its payment-method discovery returned:
- 32 payment channels;
- 7 payment categories;
- examples included QRIS, Virtual Account, E-Wallet, credit card, convenience store, payment link and BNPL/installments.

This is a dated, merchant/account-specific observation from one successful Sandbox MCP session. It is not a global DOKU availability guarantee and must not be hard-coded. Agents should call the live discovery tool and inspect its current response, merchant entitlements and category/channel values.

The earlier authentication failures in that session were resolved by using the MCP-specific API key contract rather than assuming REST Client ID/Secret Key authentication. Do not store the actual key or its Base64 representation in this repository.

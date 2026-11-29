# Workflow: DOKU MCP Server

1. Obtain DOKU MCP API Key and merchant permission from DOKU.
2. Configure the exact MCP endpoint/transport and required headers from the current DOKU MCP guide.
3. Keep Sandbox and Production endpoint/key pairs separate.
4. Connect and list available tools.
5. Inspect every tool schema, side effect and permission before calling it.
6. Use read-only tools first.
7. Require explicit human approval for payment creation, refunds, payouts and other money movement.
8. Never place API keys or access tokens in logs, prompts or source control.
9. After a money-moving operation, verify the result using DOKU payment status and/or signed notification; do not trust a tool-call success alone.

MCP authentication is separate from REST API signing. Do not reuse MCP API-key construction in Non-SNAP or SNAP HTTP requests.

Official sources:
- https://developers.doku.com/accept-payments/doku-mcp-server.md
- https://docs.doku.com/accept-payments/integration-tools/doku-mcp-server.md


## Observed Sandbox result

A Sandbox merchant session on 2026-11-29 returned 32 payment channels in 7 categories after MCP authentication succeeded. This is a dated account-level observation, not a static catalogue. Query live tools at runtime; do not generate hard-coded assumptions from this count.

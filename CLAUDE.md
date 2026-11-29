# AI assistant instructions

This repository is an AI-first DOKU knowledge base for developing payment integrations in Rust. It is not a running SDK or deployable application.

Before coding, read AGENTS.md and docs/ai/README.md. Select product and protocol using docs/ai/decision-tree.md and docs/ai/protocol-selection.md. Find operations in docs/ai/endpoint-catalog.md and docs/official-reference-index.md, then inspect the linked official page.

Never guess endpoint paths, channel codes, request fields, response fields, permissions, credentials or status behavior. Mark missing facts UNKNOWN and request the relevant official page or merchant-specific activation details. Keep Non-SNAP, SNAP B2B RSA token, SNAP symmetric HMAC-SHA512 transaction, SNAP asymmetric RSA transaction and MCP authentication distinct.

When generating Rust, sign the exact bytes sent, preserve the exact request target, handle timeouts as ambiguous, verify response signatures where documented, and build idempotent webhooks using raw request bytes. Never treat browser redirects as payment proof. Do not call this repository a usable Cargo SDK.

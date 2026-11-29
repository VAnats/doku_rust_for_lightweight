# Copilot instructions

This repository is a documentation and code-reference corpus for AI-assisted DOKU integrations in Rust. It is intentionally NOT a runnable SDK.

Read AGENTS.md, docs/ai/README.md and docs/ai/protocol-selection.md first. Use docs/ai/endpoint-catalog.md to identify the operation and its official source. The exact DOKU endpoint page is authoritative; the repository index is a discovery aid, not proof that every schema has been transcribed.

Do not guess paths, headers, channel IDs, field requirements, merchant permissions or error handling. Distinguish Non-SNAP HMAC-SHA256, SNAP B2B RSA token signature, SNAP symmetric HMAC-SHA512 transaction signature, SNAP asymmetric RSA transaction signature and DOKU MCP authentication. For Rust examples, serialize once and sign the exact wire bytes; verify response signatures where required; verify webhooks against raw bytes and make processing idempotent. Label unknowns explicitly and cite source URLs.

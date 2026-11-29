# AI agent instructions

Read `DOKU_AI.md` first. Do not preload the repository.

Resolve the task using `catalog/context-routing.json`, then build a minimal context pack with `tools/build_context.py`. Read only the selected operation, protocol and product documents. Use `--deep` only for broad workflow research and `--for-code` when generating Rust.

The official operation page is authoritative. Never guess endpoint contracts, credentials, merchant activation, status transitions or retry behavior. Mark conflicts as NEEDS_CONFIRMATION. For implementation, sign the exact wire bytes, verify notifications over raw bytes, preserve idempotency, and do not treat redirects as payment proof.

This repository is an AI reference corpus, not a runnable SDK.

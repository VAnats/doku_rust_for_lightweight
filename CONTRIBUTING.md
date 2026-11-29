# Contributing

Thanks for improving this independent Rust integration reference.

## Contribution rules

1. Use the current official DOKU documentation as the source of truth.
2. Link the exact source page for every endpoint, field, signature, response code and callback claim.
3. Do not guess endpoint paths, channel IDs, required fields or error meanings.
4. Keep Non-SNAP, SNAP, MCP and any product-specific authentication separated.
5. Add unit tests for canonical strings, body digests, signature encoding and verification.
6. Add opt-in Sandbox contract tests only; never make real-money requests in default CI.
7. Do not commit credentials, access tokens, private keys, real customer payloads or card data.
8. Update the coverage matrix and official reference index when adding a product.
9. Prefer typed models for stable, documented structures while retaining generic Serde payload support for evolving schemas.
10. Run formatting, tests and Clippy before opening a pull request.

## Pull request checklist

- [ ] Source documentation URL and checked date included.
- [ ] Request method, endpoint path and environment recorded.
- [ ] Headers and signature family verified.
- [ ] Body is signed exactly as sent.
- [ ] Response and failure shapes documented.
- [ ] Notification/status/retry behavior documented.
- [ ] Tests cover valid and invalid inputs.
- [ ] Coverage and reference index updated.

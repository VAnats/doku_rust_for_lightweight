# DOKU source audit log

Last checked: 2026-11-29.

## Official indexes opened

- https://developers.doku.com/llms.txt — current developer API index (184 lines at review time).
- https://docs.doku.com/llms.txt — current product/dashboard documentation index (222 lines at review time).

The indexes expose Markdown source pages and GitBook MCP access. They are authoritative discovery surfaces; the local reference index deliberately points to them rather than duplicating their full content.

## Exact operation pages reviewed in this pass

- Non-SNAP request signature and response signature.
- SNAP symmetric and asymmetric signature guides.
- SNAP B2B access-token guide.
- DOKU Checkout backend integration.
- SNAP QRIS operation page (all six operations).
- BCA SNAP VA guide.
- DANA SNAP E-Wallet.
- OVO SNAP E-Wallet.
- Allo Bank SNAP Direct Debit.
- Alfa Group Non-SNAP O2O.

Additional provider sources were catalogued as DISCOVERED where full request/response schema extraction was not completed.

## Known source inconsistencies

See [source-inconsistencies.md](../ai/source-inconsistencies.md). Key examples:
- SNAP B2B token timestamp prose vs sample.
- SNAP QRIS B2B2C payment schema nesting.
- Allo Bank unbinding table path vs OpenAPI reference.
- Alfa reusable_status type label vs sample JSON.
- BCA timestamp format vs generic QRIS zone-offset format.

## Maintenance rule

Each newly extracted operation must update:
1. \`catalog/operations.json\`.
2. The focused product/provider guide.
3. \`catalog/context-routing.json\` so AI can retrieve it without loading unrelated docs.
4. \`docs/coverage.md\` and this audit log.
5. Tests in \`tests/\` if routing or context behavior changes.

Never upgrade DISCOVERED to SPEC_EXTRACTED merely because a page URL exists.

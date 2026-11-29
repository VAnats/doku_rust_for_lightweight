# Maintaining the DOKU knowledge base

## Sources of truth

- Developer API reference: https://developers.doku.com/
- Developer index: https://developers.doku.com/llms.txt
- Developer docs MCP: https://developers.doku.com/~gitbook/mcp
- Product/dashboard docs: https://docs.doku.com/
- Product docs index: https://docs.doku.com/llms.txt
- Product docs MCP: https://docs.doku.com/~gitbook/mcp

## Update workflow

1. Retrieve both upstream llms.txt indexes.
2. Diff them against docs/official-reference-index.md and catalog/official-pages.yml.
3. Add new pages and mark removed pages without deleting history.
4. Read the exact changed API page in Markdown mode (append .md where available).
5. Extract operation IDs, methods, exact paths, headers, schema properties, constraints, examples, response codes, callbacks and lifecycle.
6. Update catalog/endpoints.yml with evidence labels.
7. Update or add docs/products/<product>.md and docs/workflows/<workflow>.md.
8. Add Rust examples/tests only when the endpoint contract is explicit.
9. Record source URL, checked date and inconsistencies in docs/sources/source-audit.md.
10. Update coverage.

## Completeness discipline

A page in the link index is DISCOVERED, not EXTRACTED. An operation in catalog is CATALOGUED, not implemented. A Rust example is EXAMPLE, not SANDBOX-TESTED. A self-sign/self-verify test is not proof of DOKU interoperability.

## Copyright

Do not bulk-copy DOKU documentation verbatim into this repository. Store original engineering summaries, structured data where allowed, minimal examples and official links. Respect DOKU's documentation terms and attribution.

# Machine-readable catalogues

- endpoints.yml: operations, known paths, protocols, headers, known schema fields, evidence status and official sources.
- official-pages.yml: machine-readable source URL manifest.

These files are AI-facing inventories, not DOKU-issued OpenAPI specifications. Do not feed endpoints.yml directly to an HTTP client or code generator as though all fields were complete. Use the per-operation official source as authority.

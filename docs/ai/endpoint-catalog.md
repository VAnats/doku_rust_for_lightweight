# Endpoint catalogue

The canonical machine-readable operation inventory is [`catalog/operations.json`](../../catalog/operations.json). Shared signing/authentication contracts are in [`catalog/protocols.json`](../../catalog/protocols.json).

Do not load the full inventory into a coding prompt. Use the task router:

```bash
python tools/build_context.py --list
python tools/build_context.py --task snap.qris.generate --for-code --output .ai-context.md
```

Operation records include:
- stable operation ID;
- product/provider and evidence status;
- HTTP method, path and environment hosts where confirmed;
- protocol ID and required headers;
- extracted request/response fields and constraints;
- official source URLs;
- explicit conflicts/unknowns.

Status meanings:
- `DISCOVERED`: source index only.
- `DOCUMENTED`: product behavior summarized.
- `SPEC_EXTRACTED`: documented endpoint fields/path extracted from cited source.
- `NEEDS_CONFIRMATION`: source is inconsistent or incomplete; do not generate a definitive production request.

The old [`catalog/endpoints.yml`](../../catalog/endpoints.yml) is retained only as a migration pointer. Do not use it as the source of truth.

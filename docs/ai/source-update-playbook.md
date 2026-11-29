# Maintaining the DOKU AI knowledge base

## Source of truth

Use the current upstream indexes:
- https://developers.doku.com/llms.txt
- https://docs.doku.com/llms.txt

Open the exact Markdown page for the product/provider/operation. Prefer the specific operation guide and downloadable OpenAPI schema over overview pages.

## Extraction transaction

For each newly found operation:
1. Record exact method, path, environment hosts, protocol, required headers and credential prerequisites.
2. Extract request/response schemas, constraints, enums, formats, success/error codes and retry semantics.
3. Extract notifications, Check Status, expiry, cancel/refund and reconciliation behavior.
4. Record source URL, check date, evidence status and source inconsistencies.
5. Add/update the operation in \`catalog/operations.json\`.
6. Add protocol facts to \`catalog/protocols.json\` only if the shared protocol itself changes.
7. Update the focused product guide and the matching task route in \`catalog/context-routing.json\`.
8. Run \`python tools/audit_kb.py\` and \`python -m unittest discover -s tests -p "test_*.py" -v\`.

## Evidence discipline

- A page in llms.txt is DISCOVERED.
- A short behavior description is DOCUMENTED.
- Method/path/schema fields are SPEC_EXTRACTED only after inspecting the operation source.
- A Rust snippet is not TESTED_SANDBOX.
- A local self-sign/self-verify test is not DOKU interoperability.
- Merchant activation, credentials, service codes and account-specific channel lists must be verified for that merchant.

Do not bulk-copy DOKU proprietary documentation. Summarize, retain minimal useful schema facts and link to the official source.

# AI knowledge base usage

Do not read this handbook plus every product guide. Start at the root [DOKU_AI.md](../../DOKU_AI.md).

## Efficient retrieval

1. Identify a task ID in [context-routing.json](../../catalog/context-routing.json).
2. Run `python tools/build_context.py --task <task-id> --for-code --output .ai-context.md`.
3. Add `--deep` only for broad lifecycle or operational analysis.
4. Inspect the exact official URL in the selected operation record before implementing.
5. Record newly extracted facts in `catalog/operations.json`, `catalog/protocols.json` and the relevant focused product guide.
6. Run `python tools/audit_kb.py` before committing.

## Sources and hierarchy

- `catalog/operations.json`: canonical operation records, path/method/headers/schema summaries and evidence.
- `catalog/protocols.json`: canonical shared signature/auth rules.
- `docs/products/`: product-specific explanation and lifecycle.
- `docs/workflows/`: cross-system workflows; load only when needed.
- `reference/rust/`: illustrative Rust patterns, not a library crate.
- Official docs: `https://developers.doku.com/llms.txt` and `https://docs.doku.com/llms.txt`.

A context pack is a focused slice. It is not a substitute for the exact current DOKU page or merchant-specific configuration.

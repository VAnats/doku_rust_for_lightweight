# DOKU context loader

This repository is a DOKU AI knowledge base, not an SDK.

Start at [DOKU_AI.md](DOKU_AI.md). Do not load all Markdown files. List and build a scoped context pack:

```bash
python tools/build_context.py --list
python tools/build_context.py --task checkout.create_payment --for-code --output .ai-context.md
```

Use the matching operation and protocol records from `catalog/operations.json` and `catalog/protocols.json`. The official page URLs are included in each selected record. Add `--deep` only when necessary.

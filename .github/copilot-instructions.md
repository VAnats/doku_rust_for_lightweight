# GitHub Copilot instructions

Use `DOKU_AI.md` as the single entrypoint. Resolve the task via `catalog/context-routing.json`; load only the matching operation/protocol/product context. Never assume every endpoint shares the same auth or schema. Read the exact current DOKU page before implementation, preserve the exact request bytes/path for signatures, and flag source conflicts as NEEDS_CONFIRMATION. Do not describe this repository as a runnable SDK.

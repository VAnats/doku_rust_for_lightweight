# Official DOKU source synchronization

The authoritative indexes are:

- https://developers.doku.com/llms.txt
- https://docs.doku.com/llms.txt

Run `python tools/sync_sources.py` from the repository root to fetch both current indexes, parse their Markdown links, compare against the latest snapshot and update the state/report only when content changes.

The synchronizer is deliberately non-destructive:
- it stores a hash and a full index snapshot for every distinct source revision;
- it reports added, removed and changed links;
- it does not silently rewrite the operation catalogue or mark records as extracted;
- a maintainer reviews new links, extracts the exact API contract and updates the relevant records in a separate change;
- old snapshots remain in Git history and in `catalog/source-index-snapshots/`.

GitHub Actions runs the check weekly and on manual dispatch from `main`. A changed index opens/updates a pull request for human review. Normal PR validation does not need network access.

A changed index is a source-change signal, not proof that a provider endpoint is new, removed, changed or enabled for a merchant. Inspect the individual official page before modifying implementation facts.

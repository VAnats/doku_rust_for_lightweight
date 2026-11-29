#!/usr/bin/env python3
"""Snapshot official DOKU llms.txt indexes and report link-level changes."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
STATE_PATH = ROOT / "catalog" / "source-index-state.json"
SNAPSHOT_DIR = ROOT / "catalog" / "source-index-snapshots"
REPORT_PATH = ROOT / "docs" / "ai" / "source-sync-report.md"

INDEXES = {
    "developers": "https://developers.doku.com/llms.txt",
    "docs": "https://docs.doku.com/llms.txt",
}
LINK_RE = re.compile(
    r"^\s*-\s+\[(?P<title>[^\]]+)\]\((?P<url>https?://[^)]+)\)(?::\s*(?P<description>.*))?$"
)


def parse_index(markdown: str) -> list[dict[str, str]]:
    """Extract first-party Markdown index links without attempting to crawl pages."""
    links: list[dict[str, str]] = []
    seen: set[str] = set()
    for line in markdown.splitlines():
        match = LINK_RE.match(line)
        if not match:
            continue
        item = {
            "title": match.group("title").strip(),
            "url": match.group("url").strip(),
            "description": (match.group("description") or "").strip(),
        }
        if item["url"] not in seen:
            seen.add(item["url"])
            links.append(item)
    return links


def compare_links(old_links: list[dict[str, str]], new_links: list[dict[str, str]]) -> dict[str, list[dict[str, str]]]:
    old_by_url = {item["url"]: item for item in old_links}
    new_by_url = {item["url"]: item for item in new_links}
    added = [new_by_url[url] for url in sorted(new_by_url.keys() - old_by_url.keys())]
    removed = [old_by_url[url] for url in sorted(old_by_url.keys() - new_by_url.keys())]
    changed = []
    for url in sorted(new_by_url.keys() & old_by_url.keys()):
        if new_by_url[url] != old_by_url[url]:
            changed.append({"before": old_by_url[url], "after": new_by_url[url]})
    return {"added": added, "removed": removed, "changed": changed}


def fetch_index(name: str, url: str) -> str:
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "VAnats-DOKU-Knowledge-Base-Source-Sync/1.0",
            "Accept": "text/plain, text/markdown, */*",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=45) as response:
            charset = response.headers.get_content_charset() or "utf-8"
            raw = response.read()
            return raw.decode(charset, errors="replace")
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        raise RuntimeError(f"Unable to fetch {name} source index ({url}): {exc}") from exc


def read_state() -> dict[str, Any]:
    if not STATE_PATH.exists():
        return {"schema_version": 1, "indexes": {}}
    try:
        value = json.loads(STATE_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"Invalid source sync state at {STATE_PATH}: {exc}") from exc
    if value.get("schema_version") != 1 or not isinstance(value.get("indexes"), dict):
        raise RuntimeError("Unsupported catalog/source-index-state.json schema")
    return value


def render_report(timestamp: str, results: dict[str, dict[str, Any]]) -> str:
    lines = [
        "# Official DOKU source-index synchronization report",
        "",
        f"Generated: {timestamp}",
        "",
        "This report compares the current official index links with the previous committed snapshots.",
        "A link change is a review signal; it does not automatically change an API contract or merchant entitlement.",
        "",
    ]
    for name, result in results.items():
        lines.extend([
            f"## {name}",
            "",
            f"- Index: {result['url']}",
            f"- SHA-256: {result['sha256']}",
            f"- Parsed links: {len(result['links'])}",
            f"- Previous snapshot: {result['previous_sha256'] or 'none (initial baseline)'}",
            "",
        ])
        diff = result["diff"]
        for label, key in (("Added", "added"), ("Removed", "removed")):
            items = diff[key]
            lines.append(f"### {label} ({len(items)})")
            if not items:
                lines.append("- None")
            else:
                for item in items:
                    lines.append(f"- [{item['title']}]({item['url']})")
            lines.append("")
        lines.append(f"### Changed metadata ({len(diff['changed'])})")
        if not diff["changed"]:
            lines.append("- None")
        else:
            for item in diff["changed"]:
                before, after = item["before"], item["after"]
                lines.append(f"- [{after['title']}]({after['url']})")
                if before["title"] != after["title"]:
                    lines.append(f"  - Title: {before['title']} -> {after['title']}")
                if before["description"] != after["description"]:
                    lines.append(f"  - Description: {before['description'] or '(empty)'} -> {after['description'] or '(empty)'}")
        lines.append("")
    lines.extend([
        "## Maintainer action",
        "",
        "Review every added/removed/changed page against the exact source. Update the operation catalogue, product guides, source-conflict register, context routes and tests only after inspecting the page itself. Do not auto-promote discovery records.",
        "",
    ])
    return "\n".join(lines)


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(content, encoding="utf-8")
    temporary.replace(path)


def run(dry_run: bool = False) -> tuple[bool, dict[str, Any]]:
    state = read_state()
    current_state = dict(state["indexes"])
    timestamp = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    results: dict[str, dict[str, Any]] = {}

    for name, url in INDEXES.items():
        markdown = fetch_index(name, url)
        digest = hashlib.sha256(markdown.encode("utf-8")).hexdigest()
        links = parse_index(markdown)
        previous = current_state.get(name, {})
        previous_hash = previous.get("sha256")
        if previous_hash == digest:
            continue
        old_links = previous.get("links", [])
        diff = compare_links(old_links, links)
        snapshot_name = f"{name}-{digest[:16]}.json"
        snapshot = {
            "schema_version": 1,
            "source_name": name,
            "index_url": url,
            "captured_at": timestamp,
            "sha256": digest,
            "parsed_link_count": len(links),
            "links": links,
            "raw_markdown": markdown,
        }
        results[name] = {
            "url": url,
            "sha256": digest,
            "links": links,
            "previous_sha256": previous_hash,
            "diff": diff,
            "snapshot": snapshot_name,
            "snapshot_data": snapshot,
        }

    if not results:
        return False, {"message": "No source-index changes detected; committed state was left untouched."}

    report_results = {
        name: {key: value for key, value in item.items() if key != "snapshot_data"}
        for name, item in results.items()
    }
    report = render_report(timestamp, report_results)
    next_state = {"schema_version": 1, "indexes": current_state}
    for name, item in results.items():
        next_state["indexes"][name] = {
            "url": item["url"],
            "sha256": item["sha256"],
            "snapshot": item["snapshot"],
            "checked_at": timestamp,
            "link_count": len(item["links"]),
            "links": item["links"],
        }

    if not dry_run:
        for item in results.values():
            snapshot_path = SNAPSHOT_DIR / item["snapshot"]
            if not snapshot_path.exists():
                write_text(snapshot_path, json.dumps(item["snapshot_data"], ensure_ascii=False, indent=2) + "\n")
        write_text(STATE_PATH, json.dumps(next_state, ensure_ascii=False, indent=2) + "\n")
        write_text(REPORT_PATH, report)

    return True, {
        "message": "Source-index changes detected." if not dry_run else "Source-index changes detected (dry-run; no files written).",
        "changed_indexes": list(results.keys()),
        "summary": {
            name: {
                "added": len(item["diff"]["added"]),
                "removed": len(item["diff"]["removed"]),
                "changed_metadata": len(item["diff"]["changed"]),
                "sha256": item["sha256"],
                "link_count": len(item["links"]),
                "snapshot": item["snapshot"],
            }
            for name, item in results.items()
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="Compare indexes without writing snapshots/state")
    args = parser.parse_args()
    try:
        _, result = run(dry_run=args.dry_run)
    except RuntimeError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

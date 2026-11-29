#!/usr/bin/env python3
"""Validate DOKU knowledge-base JSON, routing and local navigation without network access."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
MD_LINK = re.compile(r"(?<!)\[[^\]]*\]\(([^)]+)\)")

def load_json(relative: str):
    path = ROOT / relative
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)

def local_target_exists(source_file: Path, target: str) -> bool:
    target = unquote(target.strip().strip("<>"))
    if not target or target.startswith("#"):
        return True
    parsed = urlsplit(target)
    if parsed.scheme or parsed.netloc:
        return True
    path_part = parsed.path
    if not path_part:
        return True
    target_path = (source_file.parent / path_part).resolve()
    return target_path.is_file() or target_path.is_dir()

def check_markdown_links(paths: list[str]) -> list[str]:
    errors = []
    for relative in paths:
        source = ROOT / relative
        if not source.is_file():
            errors.append(f"Missing Markdown file: {relative}")
            continue
        content = source.read_text(encoding="utf-8")
        for match in MD_LINK.finditer(content):
            target = match.group(1).split()[0]
            if not local_target_exists(source, target):
                errors.append(f"Broken local link: {relative} -> {target}")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--deep-links", action="store_true", help="Check local Markdown links in every docs/**/*.md file")
    args = parser.parse_args()

    errors: list[str] = []
    try:
        routing = load_json("catalog/context-routing.json")
        operations_doc = load_json("catalog/operations.json")
        protocols_doc = load_json("catalog/protocols.json")
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot load JSON catalogue: {exc}", file=sys.stderr)
        return 1

    operations = operations_doc.get("operations", [])
    protocols = protocols_doc.get("protocols", [])
    tasks = routing.get("tasks", {})
    op_ids = [item.get("id") for item in operations]
    protocol_ids = [item.get("id") for item in protocols]
    op_set, protocol_set = set(op_ids), set(protocol_ids)

    if len(op_ids) != len(op_set):
        errors.append("Duplicate operation IDs in catalog/operations.json")
    if len(protocol_ids) != len(protocol_set):
        errors.append("Duplicate protocol IDs in catalog/protocols.json")

    for operation in operations:
        for field in ("id", "product", "status", "source"):
            if not operation.get(field):
                errors.append(f"Operation missing {field}: {operation.get('id')}")
        schema_coverage = operation.get("schema_coverage")
        if schema_coverage not in {"discovery_only", "partial", "partial_blocked", "full"}:
            errors.append(f"Operation {operation.get('id')} has invalid schema_coverage: {schema_coverage}")
        if operation.get("status") == "DISCOVERED" and schema_coverage != "discovery_only":
            errors.append(f"DISCOVERED operation {operation.get('id')} must use discovery_only coverage")
        if operation.get("status") == "NEEDS_CONFIRMATION" and schema_coverage != "partial_blocked":
            errors.append(f"NEEDS_CONFIRMATION operation {operation.get('id')} must use partial_blocked coverage")
        if operation.get("status") == "SPEC_EXTRACTED" and schema_coverage not in {"partial", "full"}:
            errors.append(f"SPEC_EXTRACTED operation {operation.get('id')} must have partial/full coverage")
        if operation.get("status") == "SPEC_EXTRACTED" and not operation.get("method"):
            errors.append(f"SPEC_EXTRACTED operation {operation.get('id')} has no method")
        if operation.get("status") == "SPEC_EXTRACTED" and not operation.get("path"):
            errors.append(f"SPEC_EXTRACTED operation {operation.get('id')} has no path")
        protocol_id = operation.get("protocol")
        if protocol_id and protocol_id not in protocol_set:
            errors.append(f"Operation {operation.get('id')} references unknown protocol {protocol_id}")
        source = operation.get("source", "")
        if source and not source.startswith("https://"):
            errors.append(f"Operation {operation.get('id')} has non-HTTPS source URL")

    for protocol in protocols:
        for field in ("id", "name", "algorithm", "sources"):
            if field not in protocol:
                errors.append(f"Protocol missing {field}: {protocol.get('id')}")
        for source in protocol.get("sources", []):
            if not source.startswith("https://"):
                errors.append(f"Protocol {protocol.get('id')} has non-HTTPS source: {source}")

    for task_id, task in tasks.items():
        for operation_id in task.get("operation_ids", []):
            if operation_id not in op_set:
                errors.append(f"Task {task_id} references missing operation {operation_id}")
        for protocol_id in task.get("protocol_ids", []):
            if protocol_id not in protocol_set:
                errors.append(f"Task {task_id} references missing protocol {protocol_id}")
        for relative in task.get("required_docs", []) + task.get("optional_docs", []) + task.get("code_docs", []):
            target = (ROOT / relative).resolve()
            if ROOT.resolve() not in target.parents or not target.is_file():
                errors.append(f"Task {task_id} routes to missing/unsafe file: {relative}")

    core_links = [
        "DOKU_AI.md", "DOKU_CONTEXT.md", "README.md", "AGENTS.md",
        "docs/ai/README.md", "docs/ai/endpoint-catalog.md",
        "docs/products/README.md", "docs/workflows/README.md",
    ]
    link_files = core_links
    if args.deep_links:
        link_files = [str(path.relative_to(ROOT)) for path in (ROOT / "docs").rglob("*.md")]
    errors.extend(check_markdown_links(link_files))

    deprecated = ROOT / "catalog/endpoints.yml"
    if deprecated.exists():
        text = deprecated.read_text(encoding="utf-8")
        if "catalog/operations.json" not in text:
            errors.append("catalog/endpoints.yml must clearly point to catalog/operations.json")

    if errors:
        print("Knowledge-base audit FAILED")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Knowledge-base audit PASSED")
    print(f"- {len(operations)} operation records")
    print(f"- {len(protocols)} protocol records")
    print(f"- {len(tasks)} context routes")
    print(f"- {len(link_files)} Markdown navigation files checked")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Build task-scoped DOKU context packs. Python standard library only."""
from __future__ import annotations
import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]

def load_json(relative: str) -> Any:
    with (ROOT / relative).open("r", encoding="utf-8") as f:
        return json.load(f)

def read_file(relative: str) -> str:
    path = (ROOT / relative).resolve()
    if ROOT.resolve() not in path.parents:
        raise ValueError(f"Refusing path outside repository: {relative}")
    if not path.is_file():
        raise FileNotFoundError(f"Context route points to missing file: {relative}")
    return path.read_text(encoding="utf-8")

def estimate_tokens(text: str) -> int:
    # Approximation for planning only. Actual tokenizer counts vary by model.
    return max(1, math.ceil(len(text) / 4))

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", help="Task ID in catalog/context-routing.json")
    parser.add_argument("--list", action="store_true", help="List supported task IDs")
    parser.add_argument("--deep", action="store_true", help="Include optional workflows and extra references")
    parser.add_argument("--for-code", action="store_true", help="Include Rust playbook and relevant code patterns")
    parser.add_argument("--output", help="Write pack to a file instead of stdout")
    parser.add_argument("--max-tokens", type=int, default=0, help="Fail if approximate pack size exceeds this limit")
    args = parser.parse_args()

    routing = load_json("catalog/context-routing.json")
    tasks = routing["tasks"]
    if args.list:
        for task_id, task in tasks.items():
            print(f"{task_id}\t{task['description']}")
        return 0
    if not args.task:
        parser.error("Provide --task or --list")
    if args.task not in tasks:
        print(f"Unknown task ID: {args.task}", file=sys.stderr)
        print("Run with --list to view routes.", file=sys.stderr)
        return 2

    task = tasks[args.task]
    operations_doc = load_json(routing["catalog_files"]["operations"])
    protocols_doc = load_json(routing["catalog_files"]["protocols"])
    wanted_ops = set(task.get("operation_ids", []))
    wanted_protocols = set(task.get("protocol_ids", []))
    operations = [x for x in operations_doc["operations"] if x.get("id") in wanted_ops]
    protocols = [x for x in protocols_doc["protocols"] if x.get("id") in wanted_protocols]
    missing_ops = wanted_ops - {x.get("id") for x in operations}
    missing_protocols = wanted_protocols - {x.get("id") for x in protocols}
    if missing_ops or missing_protocols:
        raise SystemExit(f"Broken route: operation IDs={sorted(missing_ops)}, protocol IDs={sorted(missing_protocols)}")

    parts = []
    for relative in routing.get("default_core_files", ["DOKU_AI.md"]):
        parts.append(f"<!-- SOURCE: {relative} -->\n{read_file(relative)}")
    parts.append(f"# TASK\n\nID: {args.task}\n\n{task['description']}")
    if protocols:
        parts.append("# SELECTED PROTOCOL RECORDS\n\n" + json.dumps(protocols, ensure_ascii=False, indent=2))
    if operations:
        parts.append("# SELECTED OPERATION RECORDS\n\n" + json.dumps(operations, ensure_ascii=False, indent=2))
    for relative in task.get("required_docs", []):
        parts.append(f"<!-- SOURCE: {relative} -->\n{read_file(relative)}")
    if args.deep:
        for relative in task.get("optional_docs", []):
            parts.append(f"<!-- SOURCE: {relative} -->\n{read_file(relative)}")
    if args.for_code:
        for relative in task.get("code_docs", []):
            parts.append(f"<!-- SOURCE: {relative} -->\n{read_file(relative)}")

    sources = set()
    for item in operations:
        if item.get("source"):
            sources.add(item["source"])
        sources.update(item.get("related_sources", []))
    for item in protocols:
        sources.update(item.get("sources", []))
    if sources:
        parts.append("# OFFICIAL SOURCES\n\n" + "\n".join(f"- {url}" for url in sorted(sources)))
    pack = "\n\n---\n\n".join(parts).rstrip() + "\n"
    token_count = estimate_tokens(pack)
    if args.max_tokens and token_count > args.max_tokens:
        print(f"Pack estimate {token_count} tokens exceeds limit {args.max_tokens}; no content was silently truncated.", file=sys.stderr)
        print("Use a narrower task or omit --deep/--for-code.", file=sys.stderr)
        return 3
    header = f"<!-- task={args.task}; approx_tokens={token_count}; deep={args.deep}; for_code={args.for_code} -->\n"
    output = header + pack
    if args.output:
        target = Path(args.output)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(output, encoding="utf-8")
        print(f"Wrote {target} (~{token_count} tokens)")
    else:
        sys.stdout.write(output)
        print(f"\n<!-- Approximate tokens: {token_count} -->", file=sys.stderr)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

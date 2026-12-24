#!/usr/bin/env python3
"""
Lightweight structured Agent Discovery & Idea Board CLI for samilab.

Operates strictly offline on memory/BOARD.jsonl (newline-delimited JSON, Git-tracked)
using Python 3 standard library only so any agent or chat can query, record, and
triage non-constitutive high-leverage discoveries in milliseconds.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path
from typing import Any

DEFAULT_BOARD = Path(__file__).resolve().parent.parent / "memory" / "BOARD.jsonl"
VALID_CATEGORIES = ("research_lead", "tooling", "data_source", "ux_media", "architecture", "infrastructure", "design")
VALID_PRIORITIES = ("high", "med", "low")
VALID_STATUSES = ("open", "parked", "promoted", "dismissed")


def load_entries(path: Path) -> list[dict[str, Any]]:
    if not path.is_file():
        return []
    entries: list[dict[str, Any]] = []
    for idx, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"{path}:{idx}: invalid JSON ({exc})") from exc
        entries.append(obj)
    return entries


def save_entries(path: Path, entries: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = "\n".join(json.dumps(e, ensure_ascii=False, separators=(",", ":")) for e in entries) + "\n"
    path.write_text(payload, encoding="utf-8")


def next_id(entries: list[dict[str, Any]], year: int) -> str:
    prefix = f"BRD-{year}-"
    max_num = 0
    for e in entries:
        eid = str(e.get("id", ""))
        if eid.startswith(prefix):
            try:
                max_num = max(max_num, int(eid[len(prefix) :]))
            except ValueError:
                pass
    return f"{prefix}{max_num + 1:03d}"


def format_entry(e: dict[str, Any], verbose: bool = False) -> str:
    head = (
        f"[{e.get('id', '?')}] ({e.get('status', '?')}/{e.get('priority', '?')}/{e.get('category', '?')}) "
        f"{e.get('date', '')} — {e.get('title', '')}"
    )
    if not verbose:
        return head
    lines = [
        head,
        f"  Detail : {e.get('detail', '')}",
        f"  Source : {e.get('source', '')}  |  Author: {e.get('author_model', '')}",
    ]
    return "\n".join(lines)


def cmd_list(args: argparse.Namespace) -> int:
    entries = load_entries(args.board)
    filtered = [
        e
        for e in entries
        if (not args.status or e.get("status") == args.status)
        and (not args.category or e.get("category") == args.category)
        and (not args.priority or e.get("priority") == args.priority)
    ]
    if args.json:
        print(json.dumps(filtered, ensure_ascii=False, indent=2))
        return 0
    if not filtered:
        print("No matching board entries.")
        return 0
    for e in filtered:
        print(format_entry(e, verbose=args.verbose))
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    q = args.query.lower()
    entries = load_entries(args.board)
    hits = [
        e
        for e in entries
        if q in json.dumps(e, ensure_ascii=False).lower()
    ]
    if args.json:
        print(json.dumps(hits, ensure_ascii=False, indent=2))
        return 0
    if not hits:
        print(f"No entries matching '{args.query}'.")
        return 0
    for e in hits:
        print(format_entry(e, verbose=True))
    return 0


def cmd_add(args: argparse.Namespace) -> int:
    entries = load_entries(args.board)
    today = dt.date.today()
    entry = {
        "id": next_id(entries, today.year),
        "date": today.isoformat(),
        "category": args.category,
        "priority": args.priority,
        "status": "open",
        "title": args.title.strip(),
        "detail": args.detail.strip(),
        "source": (args.source or "").strip(),
        "author_model": args.author.strip(),
    }
    entries.append(entry)
    save_entries(args.board, entries)
    print(f"Added {entry['id']}: {entry['title']}")
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    entries = load_entries(args.board)
    updated = False
    for e in entries:
        if e.get("id") == args.id:
            e["status"] = args.status
            updated = True
            break
    if not updated:
        print(f"ERROR: entry '{args.id}' not found.", file=sys.stderr)
        return 1
    save_entries(args.board, entries)
    print(f"Updated {args.id} -> status={args.status}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="samilab Agent Discovery & Idea Board CLI")
    p.add_argument("--board", type=Path, default=DEFAULT_BOARD, help="Path to BOARD.jsonl")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list", help="List board entries")
    p_list.add_argument("--status", choices=VALID_STATUSES)
    p_list.add_argument("--category", choices=VALID_CATEGORIES)
    p_list.add_argument("--priority", choices=VALID_PRIORITIES)
    p_list.add_argument("-v", "--verbose", action="store_true")
    p_list.add_argument("--json", action="store_true")
    p_list.set_defaults(func=cmd_list)

    p_search = sub.add_parser("search", help="Case-insensitive full-text search across board entries")
    p_search.add_argument("query")
    p_search.add_argument("--json", action="store_true")
    p_search.set_defaults(func=cmd_search)

    p_add = sub.add_parser("add", help="Append a new discovery or idea")
    p_add.add_argument("--category", required=True, choices=VALID_CATEGORIES)
    p_add.add_argument("--priority", default="med", choices=VALID_PRIORITIES)
    p_add.add_argument("--title", required=True)
    p_add.add_argument("--detail", required=True)
    p_add.add_argument("--source", default="")
    p_add.add_argument("--author", default="antigravity / Gemini 4 Neon")
    p_add.set_defaults(func=cmd_add)

    p_stat = sub.add_parser("status", help="Update an entry's status")
    p_stat.add_argument("id")
    p_stat.add_argument("status", choices=VALID_STATUSES)
    p_stat.set_defaults(func=cmd_status)
    return p


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())

"""Command-line interface for recording sold comparable sales."""

from __future__ import annotations

import argparse
import csv
import sys
from typing import Any, Sequence

from . import pricing
from .storage import DEFAULT_DB_PATH, add_comp, load, save

VALID_SOURCES = ("ebay", "amazon")


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="resale-comps",
        description="Record recently sold comparable items for eBay and Amazon reselling.",
    )
    parser.add_argument(
        "--db",
        default=DEFAULT_DB_PATH,
        help=f"Path to the local JSON database (default: {DEFAULT_DB_PATH})",
    )

    sub = parser.add_subparsers(dest="command", required=True)

    add_p = sub.add_parser("add", help="Record a newly sold comparable item")
    add_p.add_argument("--source", required=True, choices=VALID_SOURCES,
                       help="Marketplace: ebay or amazon")
    add_p.add_argument("--title", required=True, help="Item title")
    add_p.add_argument("--condition", required=True, help="Item condition (e.g. Used, Like New)")
    add_p.add_argument("--price", required=True, type=float, help="Sold price")
    add_p.add_argument("--sold-date", required=True, help="Date sold (YYYY-MM-DD)")
    add_p.add_argument("--category", default="", help="Item category")
    add_p.add_argument("--url", default="", help="Source listing URL (optional)")
    add_p.add_argument("--notes", default="", help="Free-form notes (optional)")

    list_p = sub.add_parser("list", help="List recorded comps")
    list_p.add_argument("--source", choices=VALID_SOURCES,
                        help="Filter by marketplace")
    list_p.add_argument("--query", default="",
                        help="Filter titles containing this text (case-insensitive)")

    stats_p = sub.add_parser("stats", help="Show price statistics for comps")
    stats_p.add_argument("--query", default="",
                         help="Compute stats for titles containing this text (case-insensitive)")

    export_p = sub.add_parser("export", help="Export comps to CSV")
    export_p.add_argument("--out", default="comps_export.csv",
                          help="Output CSV path (default: comps_export.csv)")

    return parser


def _filter(comps: list[dict[str, Any]], source: str | None, query: str) -> list[dict[str, Any]]:
    result = comps
    if source:
        result = [c for c in result if c.get("source") == source]
    if query:
        q = query.lower()
        result = [c for c in result if q in str(c.get("title", "")).lower()]
    return result


def _format_money(value: float | None) -> str:
    if value is None:
        return "-"
    return f"${value:,.2f}"


def cmd_add(args: argparse.Namespace) -> int:
    comp = {
        "source": args.source,
        "title": args.title,
        "condition": args.condition,
        "price": float(args.price),
        "sold_date": args.sold_date,
        "category": args.category,
        "url": args.url,
        "notes": args.notes,
    }
    add_comp(comp, args.db)
    print(f"Added {args.source} comp: {args.title} — {_format_money(args.price)}")
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    comps = _filter(load(args.db), args.source, args.query)
    if not comps:
        print("No comps found.")
        return 0
    for c in comps:
        print(
            f"{c.get('sold_date','')} | {c.get('source','').upper():<6} | "
            f"{_format_money(c.get('price')):>10} | {c.get('condition',''):<12} | {c.get('title','')}"
        )
    print(f"\n{len(comps)} comp(s)")
    return 0


def cmd_stats(args: argparse.Namespace) -> int:
    comps = _filter(load(args.db), None, args.query)
    prices = [float(c["price"]) for c in comps if "price" in c]
    summary = pricing.stats(prices)
    label = f"for query '{args.query}'" if args.query else "over all comps"
    print(f"Price statistics {label}:")
    print(f"  count : {summary['count']}")
    print(f"  min   : {_format_money(summary['min'])}")
    print(f"  max   : {_format_money(summary['max'])}")
    print(f"  avg   : {_format_money(summary['average'])}")
    print(f"  median: {_format_money(summary['median'])}")
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    comps = load(args.db)
    fields = ["source", "title", "condition", "price", "sold_date", "category", "url", "notes"]
    with open(args.out, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for c in comps:
            writer.writerow({f: c.get(f, "") for f in fields})
    print(f"Exported {len(comps)} comp(s) to {args.out}")
    return 0


_COMMANDS = {
    "add": cmd_add,
    "list": cmd_list,
    "stats": cmd_stats,
    "export": cmd_export,
}


def main(argv: Sequence[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)
    handler = _COMMANDS[args.command]
    return handler(args)


if __name__ == "__main__":
    sys.exit(main())

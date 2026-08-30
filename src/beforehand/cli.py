"""Command-line interface for beforehand.

    python -m beforehand.cli ingest tests/fixtures/sample.txt
    python -m beforehand.cli list
    python -m beforehand.cli sweep
    python -m beforehand.cli sweep --today 2027-02-09

The --today flag is how you test the sweep without waiting months for a real
deadline to arrive. It is the single most useful thing in this file.
"""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path

from beforehand import config, store
from beforehand.extractor import extract, load_text


def cmd_ingest(args: argparse.Namespace) -> None:
    path = Path(args.path)
    text = load_text(path)
    print(f"Read {len(text)} chars from {path.name}. Extracting via {config.MODEL_PROVIDER}…\n")

    result = extract(text)

    conn = store.connect()
    stored = store.save(
        conn, owner=args.owner, source_document=path.name, commitments=result.commitments
    )

    print(f"{result.document_type}: {len(stored)} commitment(s) extracted")
    for s in stored:
        c = s.commitment
        print(
            f"  [{c.kind}] {c.summary} -> act by {c.action_date.isoformat()} "
            f"(confidence {c.confidence:.2f})"
        )
        print(f"      cites: \u201c{c.source_quote[:70]}\u2026\u201d")

    if result.unclear:
        print("\nCouldn't pin these down — these go in the confirmation reply:")
        for question in result.unclear:
            print(f"  ? {question}")


def cmd_list(args: argparse.Namespace) -> None:
    conn = store.connect()
    items = store.all(conn)

    if not items:
        print("Nothing tracked yet. Run 'ingest' on a document first.")
        return

    for s in items:
        c = s.commitment
        print(f"[{s.status:8}] {c.action_date}  {c.counterparty:22}  {c.summary}")


def cmd_sweep(args: argparse.Namespace) -> None:
    today = date.fromisoformat(args.today) if args.today else date.today()

    conn = store.connect()
    due = store.due(conn, today, config.SWEEP_HORIZON_DAYS)
    total = len(store.all(conn))

    print(
        f"Sweep for {today}: {total} tracked, {len(due)} need attention "
        f"(horizon {config.SWEEP_HORIZON_DAYS} days).\n"
    )

    for s in due:
        c = s.commitment
        days = (c.action_date - today).days
        when = "today" if days == 0 else (f"in {days} days" if days > 0 else f"{-days} days ago")
        print(f"  {c.counterparty}: {c.summary}")
        print(f"    act {when} (trigger {c.trigger_date})")
        print(f"    cites: \u201c{c.source_quote[:70]}\u2026\u201d\n")

    if not due:
        print("  Nothing to surface. This is the normal case, and the point.")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="bh")
    subparsers = parser.add_subparsers(dest="command", required=True)

    ingest = subparsers.add_parser(
        "ingest", help="Extract commitments from a document and store them"
    )
    ingest.add_argument("path", help="Path to a .txt or .pdf document")
    ingest.add_argument(
        "--owner",
        default=config.DEFAULT_OWNER,
        required=not config.DEFAULT_OWNER,
        help="Owner email for the stored commitments",
    )
    ingest.set_defaults(func=cmd_ingest)

    listing = subparsers.add_parser("list", help="Show every tracked commitment")
    listing.set_defaults(func=cmd_list)

    sweep = subparsers.add_parser("sweep", help="Find commitments needing action")
    sweep.add_argument(
        "--today",
        help="YYYY-MM-DD. Simulate a future date to test without waiting.",
    )
    sweep.set_defaults(func=cmd_sweep)

    return parser


def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)
    args.func(args)


if __name__ == "__main__":
    main()
#!/usr/bin/env python3
"""Book Tracker — a tiny command-line reading log.

Keep track of the books you want to read, are reading, and have finished.
Your library is stored in a plain JSON file (books.json) next to this script,
so it's easy to back up, edit by hand, or feed into other tools.

Usage:
    python book_tracker.py add "Title" "Author"      Add a book to your list
    python book_tracker.py list                      List every book
    python book_tracker.py list --status reading     List only one shelf
    python book_tracker.py start "Title"             Mark a book as reading
    python book_tracker.py finish "Title"            Mark a book as finished
    python book_tracker.py remove "Title"            Remove a book
    python book_tracker.py stats                     Counts for each shelf

Statuses: want, reading, finished.
"""

import argparse
import json
import sys
from pathlib import Path

DATA_FILE = Path(__file__).with_name("books.json")
STATUSES = ("want", "reading", "finished")
STATUS_LABELS = {"want": "Want to Read", "reading": "Reading", "finished": "Finished"}


def load_books() -> list[dict]:
    """Read the library from disk; a missing file means an empty library."""
    if not DATA_FILE.exists():
        return []
    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        sys.exit(f"Error: {DATA_FILE.name} is not valid JSON. Fix or delete it and try again.")


def save_books(books: list[dict]) -> None:
    DATA_FILE.write_text(json.dumps(books, indent=2) + "\n", encoding="utf-8")


def find_book(books: list[dict], title: str) -> dict | None:
    """Case-insensitive title lookup."""
    for book in books:
        if book["title"].lower() == title.lower():
            return book
    return None


def cmd_add(args) -> None:
    books = load_books()
    if find_book(books, args.title):
        sys.exit(f"'{args.title}' is already in your library.")
    books.append({"title": args.title, "author": args.author, "status": "want"})
    save_books(books)
    print(f"Added '{args.title}' by {args.author} to Want to Read.")


def cmd_list(args) -> None:
    books = load_books()
    if args.status:
        books = [b for b in books if b["status"] == args.status]
    if not books:
        print("Nothing on this shelf yet.")
        return
    for book in books:
        print(f"[{STATUS_LABELS[book['status']]}] {book['title']} — {book['author']}")


def _set_status(args, status: str, verb: str) -> None:
    books = load_books()
    book = find_book(books, args.title)
    if book is None:
        sys.exit(f"'{args.title}' isn't in your library. Add it first.")
    book["status"] = status
    save_books(books)
    print(f"'{book['title']}' marked as {verb}.")


def cmd_start(args) -> None:
    _set_status(args, "reading", "Reading")


def cmd_finish(args) -> None:
    _set_status(args, "finished", "Finished")


def cmd_remove(args) -> None:
    books = load_books()
    book = find_book(books, args.title)
    if book is None:
        sys.exit(f"'{args.title}' isn't in your library.")
    books.remove(book)
    save_books(books)
    print(f"Removed '{book['title']}'.")


def cmd_stats(args) -> None:
    books = load_books()
    counts = {status: 0 for status in STATUSES}
    for book in books:
        counts[book["status"]] += 1
    for status in STATUSES:
        print(f"{STATUS_LABELS[status]}: {counts[status]}")
    print(f"Total: {len(books)}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Track the books you read.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="Add a book to Want to Read")
    p_add.add_argument("title")
    p_add.add_argument("author")
    p_add.set_defaults(func=cmd_add)

    p_list = sub.add_parser("list", help="List books")
    p_list.add_argument("--status", choices=STATUSES, help="Only show one shelf")
    p_list.set_defaults(func=cmd_list)

    p_start = sub.add_parser("start", help="Mark a book as Reading")
    p_start.add_argument("title")
    p_start.set_defaults(func=cmd_start)

    p_finish = sub.add_parser("finish", help="Mark a book as Finished")
    p_finish.add_argument("title")
    p_finish.set_defaults(func=cmd_finish)

    p_remove = sub.add_parser("remove", help="Remove a book")
    p_remove.add_argument("title")
    p_remove.set_defaults(func=cmd_remove)

    p_stats = sub.add_parser("stats", help="Show counts per shelf")
    p_stats.set_defaults(func=cmd_stats)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()

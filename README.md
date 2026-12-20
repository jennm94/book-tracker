# Book Tracker 📚

A small command-line reading tracker written in Python — no dependencies, just Python 3. Track the books you **want to read**, are **reading**, and have **finished**. Your library lives in a plain `books.json` file, so it's easy to back up or edit by hand.

## Usage

```bash
python book_tracker.py add "A Whole New World" "Liz Braswell"
python book_tracker.py list
python book_tracker.py list --status reading
python book_tracker.py start "A Whole New World"
python book_tracker.py finish "A Whole New World"
python book_tracker.py remove "A Whole New World"
python book_tracker.py stats
```

## Commands

| Command | What it does |
| --- | --- |
| `add "Title" "Author"` | Add a book to Want to Read |
| `list [--status want\|reading\|finished]` | Show the whole library, or one shelf |
| `start "Title"` | Mark a book as Reading |
| `finish "Title"` | Mark a book as Finished |
| `remove "Title"` | Take a book out of the library |
| `stats` | Counts for each shelf |

## Why I built it

A learning project in clean, dependency-free Python: argument parsing with `argparse`, JSON persistence, and small functions that each do one thing. It mirrors how I track my real reading — three shelves, nothing fancier than it needs to be.

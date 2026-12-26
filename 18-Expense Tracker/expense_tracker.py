"""Store expenses and summarize category totals."""

import argparse
import sqlite3
import sys
from contextlib import closing
from pathlib import Path


def create_schema(database: sqlite3.Connection) -> None:
    database.execute(
        """CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY,
            category TEXT NOT NULL CHECK (length(category) > 0),
            cents INTEGER NOT NULL CHECK (cents > 0)
        )"""
    )


def add_expense(database: sqlite3.Connection, category: str, cents: int) -> None:
    category = category.strip()
    if not category:
        raise ValueError("category cannot be blank")
    if not 1 <= cents <= 2**63 - 1:
        raise ValueError("cents must be a positive SQLite integer")
    database.execute(
        "INSERT INTO expenses (category, cents) VALUES (?, ?)", (category, cents)
    )


def category_totals(database: sqlite3.Connection) -> list[tuple[str, int]]:
    return database.execute(
        """SELECT category, SUM(cents)
           FROM expenses
           GROUP BY category
           ORDER BY category"""
    ).fetchall()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Record and summarize expenses.")
    parser.add_argument("--db", type=Path, default=Path("expenses.db"))
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add", help="record an expense")
    add.add_argument("category")
    add.add_argument("cents", type=int)
    commands.add_parser("summary", help="show category totals")
    args = parser.parse_args(argv)

    try:
        with closing(sqlite3.connect(args.db)) as database, database:
            create_schema(database)
            if args.command == "add":
                add_expense(database, args.category, args.cents)
            else:
                totals = category_totals(database)
                if not totals:
                    print("No expenses recorded.")
                for category, cents in totals:
                    print(f"{category}: {cents} cents")
    except ValueError as error:
        parser.error(str(error))
    except sqlite3.Error as error:
        print(f"Database error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

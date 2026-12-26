# Expense tracker

Build a command that saves expenses and summarizes spending by category. Use integer cents, a local SQLite file, and the standard library. Try each milestone before reading the reference implementation.

1. Create an expenses table with a primary key, category, and strictly positive amount in cents.
2. Add an expense after trimming its category. Report invalid amounts or blank categories with a clear message.
3. Query category totals in alphabetical order with one SQL query.
4. Connect the functions to the `add` and `summary` subcommands. The `--db` option lets each test use its own database.
5. Run the tests, install the package, and try the installed command from a different folder.

## Run the reference implementation

From this project directory, run:

```text
python -m expense_tracker --db demo.db add books 1250
python -m expense_tracker --db demo.db add travel 325
python -m expense_tracker --db demo.db add books 500
python -m expense_tracker --db demo.db summary
python -m unittest discover -v
```

For a fresh database, the summary is:

```text
books: 1750 cents
travel: 325 cents
```

For `add books 0`, expect an error and exit status 2. An empty database should print `No expenses recorded.`

## Install the command

Run `python -m pip install -e .` inside a virtual environment from this directory. Then run `expense-tracker --help`. Use `python -m pip wheel --no-deps . --wheel-dir dist` to build an installable wheel. Point `--db` at an absolute path if you want to use the same database from different working directories.

Continue with the [transactional CSV import exercise](../PRACTICE.md#3-transactional-imports).

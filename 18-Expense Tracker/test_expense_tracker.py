import io
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from expense_tracker import main


class ExpenseTrackerTests(unittest.TestCase):
    def setUp(self):
        directory = self.enterContext(tempfile.TemporaryDirectory())
        self.options = ["--db", str(Path(directory) / "expenses.db")]

    def summary(self):
        output = io.StringIO()
        with redirect_stdout(output):
            self.assertEqual(main(self.options + ["summary"]), 0)
        return output.getvalue()

    def test_expenses_persist_and_group_by_category(self):
        for category, cents in [("travel", "325"), (" books ", "1250"), ("books", "500")]:
            self.assertEqual(main(self.options + ["add", category, cents]), 0)
        self.assertEqual(self.summary(), "books: 1750 cents\ntravel: 325 cents\n")

    def test_empty_database(self):
        self.assertEqual(self.summary(), "No expenses recorded.\n")

    def test_invalid_expenses_do_not_affect_existing_totals(self):
        self.assertEqual(main(self.options + ["add", "books", "100"]), 0)
        for category, cents in [(" ", "100"), ("books", "0"), ("books", "-1")]:
            with self.subTest(category=category, cents=cents):
                with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as error:
                    main(self.options + ["add", category, cents])
                self.assertEqual(error.exception.code, 2)
        self.assertEqual(self.summary(), "books: 100 cents\n")


if __name__ == "__main__":
    unittest.main()

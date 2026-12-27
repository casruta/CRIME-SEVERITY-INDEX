import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts.explore_data import (
    CLEAN, COPIES, ROOT, check_changes, check_copy, check_years, load, read_rows,
)


class DataFileTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = CLEAN.read_text(encoding="utf-8")
        cls.values, _ = load()

    def load_modified(self, original, replacement):
        self.assertIn(original, self.text)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "data.csv"
            path.write_text(self.text.replace(original, replacement, 1), encoding="utf-8")
            return load(path)[0]

    def test_committed_files_and_summary(self):
        result = subprocess.run(
            [sys.executable, "-B", str(ROOT / "scripts" / "explore_data.py"), "--check"],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_guide_row_counts(self):
        guide = (ROOT / "Clean Data" / "README.md").read_text(encoding="utf-8")
        files = [CLEAN, *COPIES, *(ROOT / "Analysis" / "data").glob("*.csv"),
                 ROOT / "docs" / "crime-perception-data.csv"]
        for path in files:
            with self.subTest(path.name):
                line = next(line for line in guide.splitlines() if line.startswith(f"| [{path.name}]"))
                self.assertIn(f"| {len(read_rows(path)[1]):,} |", line)

    def test_rejects_duplicate_row(self):
        row = "1998,Canada,Crime severity index,Index,v44312461,118.84,2\n"
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            self.load_modified(row, row * 2)

    def test_rejects_unexplained_zero_and_text(self):
        for value, message in (("0.0", "Unexplained zero"), ("-5", "Impossible"), ("n/a", "not a number")):
            with self.subTest(value), self.assertRaisesRegex(ValueError, message):
                self.load_modified("v44312461,118.84,", f"v44312461,{value},")

    def test_rejects_missing_year(self):
        values = {key: value for key, value in self.values.items()
                  if key != ("Canada", "Crime severity index", 2010)}
        with self.assertRaisesRegex(ValueError, "Missing years"):
            check_years(values)

    def test_rejects_change_that_does_not_match_its_index(self):
        values = {**self.values, ("Canada", "Crime severity index", 2010): self.values[
            "Canada", "Crime severity index", 2010] + 1}
        with self.assertRaisesRegex(ValueError, "does not match its index"):
            check_changes(values)

    def test_rejects_chart_copy_that_differs(self):
        values = {**self.values, ("Canada", "Crime severity index", 2010): None}
        for path in COPIES:
            with self.subTest(path.name), self.assertRaisesRegex(ValueError, "differs"):
                check_copy(path, values)


if __name__ == "__main__":
    unittest.main()

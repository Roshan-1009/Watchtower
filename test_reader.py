"""Run with python -m unittest -v from the Watchtower folder."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("watchtower.py")


def run_reader(*args):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args], capture_output=True, text=True
    )


class ReaderTests(unittest.TestCase):
    def test_sample(self):
        result = run_reader()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Records: 8", result.stdout.splitlines())
        self.assertIn("8  2026-12-16T09:10:00Z REPORT_VIEWED", result.stdout)

    def test_whitespace_only(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "blank.log"
            path.write_text("  \n\t\n", encoding="utf-8")
            result = run_reader(str(path))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Records: 0", result.stdout.splitlines())

    def test_missing_file(self):
        with tempfile.TemporaryDirectory() as folder:
            result = run_reader(str(Path(folder) / "missing.log"))
            self.assertEqual(result.returncode, 1)
            self.assertIn("Cannot read", result.stderr)


if __name__ == "__main__":
    unittest.main()

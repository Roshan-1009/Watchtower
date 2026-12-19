import unittest
import subprocess
import sys

class TestWatchtower(unittest.TestCase):

    def setUp(self):
        self.result = subprocess.run(
            [sys.executable, "practice.py"],
            capture_output=True,
            text=True
        )

    def test_execution(self):
        self.assertEqual(self.result.returncode, 0)

    def test_total_records(self):
        self.assertIn(
            "Total log entries: 8",
            self.result.stdout.splitlines()
        )
    def test_unique_events(self):
        self.assertIn(
                    "Unique events: 4",
                    self.result.stdout.splitlines()
                )
    def test_successful_logins(self):
        self.assertIn(
            "LOGIN_OK: 3",
            self.result.stdout.splitlines()
        )
    def test_failed_logins(self):
        self.assertIn(
            "LOGIN_FAILED: 3",
            self.result.stdout.splitlines()
        )
    def test_logout(self):
        self.assertIn(
            "LOGOUT: 1",
            self.result.stdout.splitlines()
        )
    def test_reports_viewed(self):
        self.assertIn(
            "REPORT_VIEWED: 1",
            self.result.stdout.splitlines()
        )

if __name__ == "__main__":
    unittest.main()
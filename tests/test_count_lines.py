from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


CLI = Path(__file__).resolve().parents[1] / "tools" / "count_lines.py"


class CountLinesTest(unittest.TestCase):
    def run_cli(self, limit):
        with TemporaryDirectory() as scratch:
            input_file = Path(scratch) / "input.txt"
            input_file.write_text("alpha\nbeta\ngamma\n", encoding="utf-8")
            return subprocess.run(
                [sys.executable, str(CLI), str(input_file), "--limit", str(limit)],
                capture_output=True,
                text=True,
                check=False,
            )

    def assert_output(self, limit, output):
        result = self.run_cli(limit)
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, output)
        self.assertEqual(result.stderr, "")

    def test_zero_limit_outputs_no_lines(self):
        self.assert_output(0, "")

    def test_positive_limit_outputs_first_lines(self):
        self.assert_output(2, "alpha\nbeta\n")

    def test_negative_limit_is_rejected_by_argument_parsing(self):
        for limit in (-1, -5):
            result = self.run_cli(limit)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, "")
            self.assertIn("--limit", result.stderr)
            self.assertIn("error", result.stderr)

    def test_negative_limit_rejected_before_reading_input(self):
        result = subprocess.run(
            [sys.executable, str(CLI), "/nonexistent/input.txt", "--limit", "-1"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("--limit", result.stderr)

    def test_missing_input_reports_error_without_traceback(self):
        with TemporaryDirectory() as scratch:
            missing = Path(scratch) / "missing.txt"
            for limit in (0, 3):
                result = subprocess.run(
                    [sys.executable, str(CLI), str(missing), "--limit", str(limit)],
                    capture_output=True,
                    text=True,
                    check=False,
                )
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertIn("error", result.stderr)
                self.assertIn(missing.name, result.stderr)
                self.assertNotIn("Traceback", result.stderr)

    def test_limit_larger_than_input_outputs_all_lines(self):
        self.assert_output(5, "alpha\nbeta\ngamma\n")

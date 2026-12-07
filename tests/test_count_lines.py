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

    def assert_read_error(self, path, result):
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertNotIn("Traceback", result.stderr)
        self.assertEqual(len(result.stderr.splitlines()), 1)
        self.assertTrue(result.stderr.endswith("\n"))
        prefix = f"count_lines: cannot read {path}: "
        self.assertTrue(result.stderr.startswith(prefix), result.stderr)
        self.assertTrue(result.stderr[len(prefix):].strip())

    def run_path(self, path):
        return subprocess.run(
            [sys.executable, str(CLI), str(path), "--limit", "1"],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_missing_file_reports_error(self):
        with TemporaryDirectory() as scratch:
            path = Path(scratch) / "missing.txt"
            self.assert_read_error(path, self.run_path(path))

    def test_invalid_utf8_reports_error(self):
        with TemporaryDirectory() as scratch:
            path = Path(scratch) / "bad.txt"
            path.write_bytes(b"alpha\n\xff\xfe\n")
            self.assert_read_error(path, self.run_path(path))

    def test_directory_reports_error(self):
        with TemporaryDirectory() as scratch:
            self.assert_read_error(scratch, self.run_path(scratch))

    def test_zero_limit_outputs_no_lines(self):
        self.assert_output(0, "")

    def test_positive_limit_outputs_first_lines(self):
        self.assert_output(2, "alpha\nbeta\n")

    def test_limit_larger_than_input_outputs_all_lines(self):
        self.assert_output(5, "alpha\nbeta\ngamma\n")

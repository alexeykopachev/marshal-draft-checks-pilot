from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


CLI = Path(__file__).resolve().parents[1] / "tools" / "count_lines.py"


class MissingInputTest(unittest.TestCase):
    def test_missing_input_exits_with_an_argument_error(self):
        with TemporaryDirectory() as scratch:
            missing = Path(scratch) / "missing.txt"
            result = subprocess.run(
                [sys.executable, str(CLI), str(missing), "--limit", "1"],
                capture_output=True,
                text=True,
                timeout=10,
                check=False,
            )

        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertEqual(result.stdout, "")
        self.assertIn(missing.name, result.stderr)
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()

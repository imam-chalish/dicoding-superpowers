import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "skills/dicoding-execution/scripts/check_regression.py"
SOURCE = b"def select(rows, key):\r\n    return rows[key]\r\n"
TEST = """import unittest
from selection import select

class Selection(unittest.TestCase):
    def test_selected(self):
        self.assertEqual('B', select(['A', 'B'], 1))
"""


class RegressionCheck(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.app = Path(folder.name) / "app"
        self.copy = Path(folder.name) / "test copy"
        for root in (self.app, self.copy):
            root.mkdir()
            (root / "selection.py").write_bytes(SOURCE)
            (root / "test_selection.py").write_text(TEST)
        self.source = self.copy / "selection.py"

    def check(self, status, *options, replacement="rows[0]", command=None):
        args = [sys.executable, SCRIPT, "--copy", self.copy, "--source", "selection.py",
                "--test", "test_selection.py", "--replace", "rows[key]", replacement,
                "--case", "test_selected", "--pass-mark", "... ok", "--fail-mark", "... FAIL",
                "--assertion", "AssertionError: 'B' != 'A'", *options, "--"]
        args.extend(command or [sys.executable, "-B", "-m", "unittest", "-v", "test_selection"])
        result = subprocess.run(args, cwd=self.app, capture_output=True, text=True)
        self.assertEqual(status, result.returncode, result.stdout + result.stderr)
        self.assertEqual(SOURCE, (self.app / "selection.py").read_bytes())
        return result.stdout + result.stderr

    def test_detects_wrong_target_and_restores_original_bytes(self):
        self.assertIn("DETECTED", self.check(0))
        self.assertEqual(SOURCE, self.source.read_bytes())

    def test_passing_test_can_miss_wrong_target(self):
        for root in (self.app, self.copy):
            (root / "test_selection.py").write_text(TEST.replace("['A', 'B']", "['B', 'B']"))
        self.assertIn("SURVIVED", self.check(1))
        self.assertEqual(SOURCE, self.source.read_bytes())

    def test_other_failure_or_bad_baseline_is_inconclusive(self):
        for args in (["--assertion", "missing"], ["--case", "test_other"], ["--fail-mark", "... ERROR"]):
            self.assertIn("INCONCLUSIVE", self.check(2, *args))
        self.assertIn("INCONCLUSIVE", self.check(2, replacement="invalid("))
        self.assertIn("INCONCLUSIVE", self.check(2, command=[sys.executable, "-c", "exit(1)"]))
        self.assertEqual(SOURCE, self.source.read_bytes())

    def test_another_failing_case_cannot_supply_the_expected_diagnostic(self):
        runner = """from pathlib import Path
import sys
if 'rows[0]' in Path('selection.py').read_text():
    print("test_selected ... FAIL\\nUnexpected error")
    print("test_other ... FAIL\\nAssertionError: 'B' != 'A'")
    sys.exit(1)
print('test_selected ... ok')
"""
        self.assertIn("INCONCLUSIVE", self.check(2, command=[sys.executable, "-c", runner]))
        self.assertEqual(SOURCE, self.source.read_bytes())

    def test_broken_restore_run_invalidates_an_expected_failure(self):
        runner = """from pathlib import Path
import sys
if 'rows[0]' in Path('selection.py').read_text():
    Path('seen').touch()
    print("test_selected ... FAIL\\nAssertionError: 'B' != 'A'")
    sys.exit(1)
print('test_selected ... ok')
sys.exit(int(Path('seen').exists()))
"""
        self.assertIn("INCONCLUSIVE", self.check(2, command=[sys.executable, "-c", runner]))
        self.assertEqual(SOURCE, self.source.read_bytes())

    def test_refuses_unsafe_or_ambiguous_replacements_before_running(self):
        for options in (["--copy", self.app], ["--source", "../app/selection.py"],
                        ["--source", "test_selection.py"], ["--replace", "rows", "other"],
                        ["--replace", "unknown", "other"], ["--replace", "rows[key]", "rows[key]"]):
            self.assertIn("INCONCLUSIVE", self.check(2, *options))
        for link in (os.symlink, os.link):
            self.source.unlink()
            link(self.app / "selection.py", self.source)
            self.assertIn("INCONCLUSIVE", self.check(2))

    def test_stale_source_or_test_is_inconclusive(self):
        for path in (self.source, self.copy / "test_selection.py"):
            original = path.read_bytes()
            path.write_bytes(original + b"\n")
            self.assertIn("INCONCLUSIVE", self.check(2))
            self.assertEqual(original + b"\n", path.read_bytes())
            path.write_bytes(original)


if __name__ == "__main__":
    unittest.main()

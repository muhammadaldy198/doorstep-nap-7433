import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main


class EntryTest(unittest.TestCase):
    def test_line_gate(self):
        main.validate(main.LINE)
        self.assertTrue(1 <= len(main.LINE) <= 200)
        self.assertIn("late", main.LINE.lower())
        self.assertNotIn("\n", main.LINE)

    def test_validate_rejects(self):
        for bad in ["", "  ", "two\nlines", "x" * 201, "no anchor here"]:
            with self.assertRaises(ValueError):
                main.validate(bad)

    def test_writes_exact_bytes(self):
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "sub", "entry.txt")
            env = dict(os.environ, ENTRY_OUTPUT=out)
            r = subprocess.run([sys.executable, main.__file__],
                               env=env, capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            data = open(out, "rb").read()
            self.assertEqual(data, main.LINE.encode("utf-8"))
            self.assertFalse(data.endswith(b"\n"))
            self.assertEqual(len(data), 106)


if __name__ == "__main__":
    unittest.main()

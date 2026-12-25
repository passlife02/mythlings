import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from mythlings.cli import main


class CliTests(unittest.TestCase):
    def invoke(self, argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main(argv)
        return code, out.getvalue(), err.getvalue()

    def test_list_has_seven_numbered_rows(self):
        code, out, err = self.invoke(["list"])
        self.assertEqual(code, 0)
        self.assertEqual(err, "")
        rows = [line for line in out.splitlines() if len(line) > 4 and line[:3].isdigit()]
        self.assertEqual([line[:3] for line in rows], [f"{n:03d}" for n in range(1, 8)])
        self.assertTrue(all(line[3:5] == "  " for line in rows))
        self.assertIn("露团·莫斯", out)
        self.assertIn("眠绢·哈欠", out)
        self.assertIn("7 keepers", out)

    def test_show_prints_full_profile(self):
        code, out, err = self.invoke(["show", "004"])
        self.assertEqual(code, 0)
        self.assertEqual(err, "")
        for phrase in ("No.004", "眠绢·哈欠", "旧梦图书管理员", "一页好梦", "灵光 96"):
            self.assertIn(phrase, out)
        code, out, err = self.invoke(["show", "mossdrop"])
        self.assertEqual((code, out.startswith("No.001")), (0, True))

    def test_unknown_keeper_is_a_clean_error(self):
        code, out, err = self.invoke(["show", "999"])
        self.assertEqual(code, 2)
        self.assertEqual(out, "")
        self.assertTrue(err.strip())

    def test_build_to_custom_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            code, out, err = self.invoke(["build", "--out", tmp])
            self.assertEqual(code, 0)
            self.assertEqual(err, "")
            self.assertIn("codex built", out)
            self.assertTrue((Path(tmp) / "index.html").is_file())
            self.assertEqual(len(list((Path(tmp) / "cards").glob("*.png"))), 7)


if __name__ == "__main__":
    unittest.main()

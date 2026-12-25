import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from mythlings import CATALOG
from mythlings.cli import main


class ForgeTests(unittest.TestCase):
    def test_forge_regenerates_all_seven_gifs_without_touching_package(self):
        with tempfile.TemporaryDirectory() as tmp:
            raw = Path(tmp) / "raw"
            sink, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(sink), contextlib.redirect_stderr(err):
                code = main(["forge", "--out", str(raw)])
            self.assertEqual(code, 0, err.getvalue())
            self.assertIn("raw sprites forged", sink.getvalue())
            out = raw / "characters" / "enemies"
            for m in CATALOG:
                gif = out / f"{m.sprite}_8x.gif"
                self.assertTrue(gif.is_file(), gif)
                with Image.open(gif) as im:
                    self.assertEqual(im.size, (128, 128))
                    self.assertGreater(im.n_frames, 0)


if __name__ == "__main__":
    unittest.main()

import tempfile
import unittest
from pathlib import Path

from PIL import Image

from mythlings import CATALOG
from mythlings.render import ART_DIR, frame, render_banner, render_card


class ArtTests(unittest.TestCase):
    def test_gifs_are_small_multi_frame_animations(self):
        expected = {"mossdrop": 8, "mistberry": 8, "honeystone": 8, "yawnveil": 8,
                    "sproutgoblin": 4, "sugarbone": 4, "duskparasol": 5}
        total = 0
        for m in CATALOG:
            path = ART_DIR / f"{m.id}.gif"
            self.assertTrue(path.is_file(), path)
            with Image.open(path) as im:
                self.assertEqual(im.size, (128, 128))
                self.assertEqual(im.n_frames, expected[m.id])
                self.assertEqual(im.info.get("loop"), 0)
                durations = []
                for i in range(im.n_frames):
                    im.seek(i)
                    durations.append(im.info["duration"])
                    self.assertEqual(im.convert("RGBA").getchannel("A").getextrema(), (0, 255))
                self.assertTrue(all(d > 0 for d in durations))
                total += im.n_frames
        self.assertEqual(total, 45)

    def test_card_is_a_print_ready_rounded_png(self):
        for m in (CATALOG[0], CATALOG[3]):
            card = render_card(m)
            self.assertEqual(card.size, (720, 1000))
            self.assertEqual(card.mode, "RGBA")
            self.assertEqual(card.getpixel((0, 0))[3], 0)
            self.assertEqual(card.getpixel((360, 500))[3], 255)
            with tempfile.TemporaryDirectory() as tmp:
                out = Path(tmp) / "card.png"
                card.save(out, optimize=True)
                with Image.open(out) as again:
                    self.assertEqual(again.size, (720, 1000))

    def test_gif_can_be_seeked_for_contact_sheets(self):
        art = frame(ART_DIR / "yawnveil.gif", at=3)
        self.assertEqual(art.mode, "RGBA")
        self.assertEqual(art.size, (128, 128))

    def test_banner_is_1280_wide(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "banner.png"
            path = render_banner(out=out)
            self.assertEqual(path, out)
            with Image.open(out) as im:
                self.assertEqual(im.size, (1280, 460))
                self.assertEqual(im.mode, "RGB")


if __name__ == "__main__":
    unittest.main()

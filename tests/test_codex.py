import re
import tempfile
import unittest
from pathlib import Path

from mythlings import CATALOG
from mythlings.codex import build_codex
from mythlings.render import ART_DIR


class CodexTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory()
        cls.out = Path(cls._tmp.name)
        cls.html_path = build_codex(out_dir=cls.out, art_dir=ART_DIR)
        cls.html = cls.html_path.read_text(encoding="utf-8")

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()

    def test_build_writes_offline_html_and_cards(self):
        self.assertEqual(self.html_path, self.out / "index.html")
        self.assertGreater(self.html_path.stat().st_size, 500_000)
        cards = sorted((self.out / "cards").glob("*.png"))
        self.assertEqual(len(cards), 7)
        self.assertEqual([p.name for p in cards], [f"{m.number}_{m.id}.png" for m in CATALOG])
        self.assertTrue((self.out / "banner.png").is_file())
        self.assertLess(len(self.html), 2_000_000, "gallery should stay portable")

    def test_everything_is_embedded_without_placeholders(self):
        for marker in ("__CATALOG__", "__ART_JSON__", "__CARD_JSON__", "__SHOWCASE_CARD__"):
            self.assertNotIn(marker, self.html)
        self.assertNotRegex(self.html, r"https?://")
        self.assertNotRegex(self.html, r"<script[^>]+\bsrc\s*=")
        self.assertNotRegex(self.html, r"<link[^>]+\bhref\s*=")
        self.assertGreaterEqual(len(re.findall(r"data:image/gif;base64,", self.html)), 7)
        self.assertGreaterEqual(len(re.findall(r"data:image/png;base64,", self.html)), 8)
        self.assertIn("MYTHLINGS", self.html)
        self.assertIn("window.MYTHLINGS", self.html)

    def test_all_characters_are_present_in_the_gallery_data(self):
        for m in CATALOG:
            self.assertIn(m.name_cn, self.html)
            self.assertIn(m.name_en, self.html)
            self.assertIn(m.quote, self.html)
            self.assertIn(m.ability_name, self.html)
            self.assertIn(f'"{m.id}"', self.html)


if __name__ == "__main__":
    unittest.main()

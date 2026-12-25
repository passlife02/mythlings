import json
import re
import unittest

from mythlings import CATALOG, STAT_NAMES, Mythling, __version__, get
from mythlings.catalog import BY_ID, BY_NUMBER, RARITY_MAX


class CatalogTests(unittest.TestCase):
    def test_release_has_seven_unique_keepers(self):
        self.assertEqual(__version__, "1.0.0")
        self.assertEqual(len(CATALOG), 7)
        self.assertEqual([m.number for m in CATALOG], [f"{i:03d}" for i in range(1, 8)])
        self.assertEqual(len({m.id for m in CATALOG}), 7)
        self.assertEqual(len({m.sprite for m in CATALOG}), 7)
        self.assertEqual(len({m.quote for m in CATALOG}), 7)
        self.assertEqual(set(BY_ID), {m.id for m in CATALOG})
        self.assertEqual(set(BY_NUMBER), {m.number for m in CATALOG})

    def test_records_are_complete_and_well_typed(self):
        fields = ["id", "number", "sprite", "base", "name_cn", "name_en", "title", "temper",
                  "element", "quote", "lore", "ability_name", "ability", "habitat",
                  "active_at", "size", "diet", "keeper_note"]
        for m in CATALOG:
            self.assertIsInstance(m, Mythling)
            for field in fields:
                self.assertIsInstance(getattr(m, field), str, f"{m.id}.{field}")
                self.assertTrue(getattr(m, field).strip(), f"{m.id}.{field} is empty")
            self.assertIn(m.rarity, range(1, RARITY_MAX + 1))
            self.assertEqual(tuple(m.stats), STAT_NAMES)
            self.assertTrue(all(isinstance(v, int) and 0 <= v <= 100 for v in m.stats.values()))
            self.assertTrue(all(re.fullmatch(r"#[0-9A-Fa-f]{6}", c) for c in (m.accent, m.accent_deep, m.soft)))
            self.assertIsInstance(m.dedications, tuple)
            self.assertTrue(all(isinstance(d, str) and d for d in m.dedications))
            json.dumps(m.as_dict(), ensure_ascii=False)
        self.assertEqual(get("yawnveil").dedications, ("封面担当", "睡前一页"))

    def test_lookup_accepts_id_and_number(self):
        hero = get("yawnveil")
        self.assertIs(hero, CATALOG[3])
        self.assertIs(get("004"), hero)
        self.assertEqual(hero.name_cn, "眠绢·哈欠")
        self.assertEqual(hero.name_en, "YAWN VEIL")
        self.assertEqual(hero.rarity, 4)
        self.assertEqual([x["label"] for x in hero.as_dict()["stats_list"]], list(STAT_NAMES))
        with self.assertRaises(KeyError):
            get("009")
        with self.assertRaises(KeyError):
            get("no-such-keeper")


if __name__ == "__main__":
    unittest.main()

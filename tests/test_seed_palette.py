import unittest

from anschmiegcv_tools.render import _apply_seed_palette


class SeedPaletteTests(unittest.TestCase):
    def test_seed_only_populates_colors_and_removes_seed(self):
        data = {"design": {"colors": {"seed": "rgb(0, 120, 135)"}}}

        updated, applied = _apply_seed_palette(data)

        self.assertTrue(applied)
        self.assertIn("name", updated["design"]["colors"])
        self.assertNotIn("seed", updated["design"]["colors"])
        self.assertIn("seed", data["design"]["colors"])

    def test_explicit_color_overrides_seed_and_missing_colors_are_generated(self):
        seed = "rgb(0, 120, 135)"
        defaults, _ = _apply_seed_palette({"design": {"colors": {"seed": seed}}})
        updated, applied = _apply_seed_palette(
            {"design": {"colors": {"seed": seed, "name": "rgb(1, 2, 3)"}}}
        )

        self.assertTrue(applied)
        self.assertEqual(updated["design"]["colors"]["name"], "rgb(1, 2, 3)")
        self.assertEqual(
            updated["design"]["colors"]["body"], defaults["design"]["colors"]["body"]
        )

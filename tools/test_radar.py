"""The radar's directory and chart must match the four pages that they are made from."""

import math
import unittest
from itertools import combinations

import radar


class RadarTest(unittest.TestCase):
    def setUp(self):
        self.entries = radar.place(radar.read_entries())

    def test_directory_and_chart_are_up_to_date(self):
        self.assertEqual(radar.main(check=True), 0, "run python tools/radar.py")

    def test_every_table_row_is_an_entry(self):
        rows = 0
        for page in radar.PAGES:
            lines = (radar.ROOT / f"content/radar/{page}.md").read_text(encoding="utf-8").splitlines()
            rows += sum(line.startswith("| ") and not line.startswith(("| Entry |", "| ---")) for line in lines)
        self.assertEqual(len(self.entries), rows)

    def test_no_two_dots_overlap(self):
        for a, b in combinations(self.entries, 2):
            self.assertGreater(math.dist((a.x, a.y), (b.x, b.y)), 20, f"{a.title} and {b.title}")


if __name__ == "__main__":
    unittest.main()

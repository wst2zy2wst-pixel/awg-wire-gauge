import io
from pathlib import Path
import unittest

from awg import CHART, dimensions, nearest_area, write_csv


class GeometryTests(unittest.TestCase):
    def test_landmarks(self):
        self.assertAlmostEqual(dimensions(36).diameter_in, 0.005)
        self.assertAlmostEqual(dimensions("4/0").diameter_in, 0.46)
        self.assertAlmostEqual(dimensions(12).area_mm2, 3.309, places=3)
        self.assertAlmostEqual(dimensions(40).diameter_mm, 0.079871, places=6)

    def test_labels(self):
        for count in range(1, 5):
            self.assertEqual(dimensions("0" * count), dimensions(f"{count}/0"))

    def test_series(self):
        self.assertEqual(len(CHART), 44)
        for a, b in zip(CHART, CHART[1:]):
            self.assertGreater(a.area_mm2, b.area_mm2)
        for w in CHART:
            self.assertEqual(dimensions(w.awg), w)
            self.assertEqual(nearest_area(w.area_mm2), w)
        self.assertEqual(nearest_area(2.5).awg, "13")

    def test_invalid(self):
        for gauge in ("", "5/0", -1, 41, "12.5", "00000"):
            with self.assertRaises(ValueError):
                dimensions(gauge)
        for value in (0, -1, True, 120, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                nearest_area(value)

    def test_published_csv(self):
        stream = io.StringIO(newline="")
        write_csv(stream)
        expected = Path(__file__).with_name("awg-chart.csv").read_bytes()
        self.assertEqual(stream.getvalue().encode("ascii"), expected)

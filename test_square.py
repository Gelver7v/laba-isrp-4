
import unittest
import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "laba_isrp_1")
)

from square import area, perimeter


class SquareTestCase(unittest.TestCase):

    # Тесты площади квадрата

    def test_area_zero(self):
        self.assertEqual(area(0), 0)

    def test_area_one(self):
        self.assertEqual(area(1), 1)

    def test_area_normal(self):
        self.assertEqual(area(5), 25)

    def test_area_large(self):
        self.assertEqual(area(100), 10000)

    def test_area_fractional(self):
        self.assertEqual(area(2.5), 6.25)

    def test_area_small(self):
        self.assertAlmostEqual(area(0.1), 0.01)

    def test_area_positive(self):
        self.assertGreater(area(5), 0)

    def test_area_scaling(self):
        self.assertEqual(area(4), 4 * area(2))

    # Тесты периметра квадрата

    def test_perimeter_zero(self):
        self.assertEqual(perimeter(0), 0)

    def test_perimeter_one(self):
        self.assertEqual(perimeter(1), 4)

    def test_perimeter_normal(self):
        self.assertEqual(perimeter(5), 20)

    def test_perimeter_large(self):
        self.assertEqual(perimeter(100), 400)

    def test_perimeter_fractional(self):
        self.assertEqual(perimeter(2.5), 10)

    def test_perimeter_small(self):
        self.assertAlmostEqual(perimeter(0.1), 0.4)

    def test_perimeter_positive(self):
        self.assertGreater(perimeter(5), 0)

    def test_perimeter_scaling(self):
        self.assertEqual(perimeter(4), 2 * perimeter(2))


if __name__ == '__main__':
    unittest.main()


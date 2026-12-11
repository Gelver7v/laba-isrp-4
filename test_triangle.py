
import unittest
import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "laba_isrp_1")
)

from triangle import area, perimeter


class TriangleTestCase(unittest.TestCase):

    # Тесты площади треугольника

    def test_area_zero_base(self):
        self.assertEqual(area(0, 5), 0)

    def test_area_zero_height(self):
        self.assertEqual(area(5, 0), 0)

    def test_area_normal(self):
        self.assertEqual(area(4, 6), 12)

    def test_area_one(self):
        self.assertEqual(area(1, 2), 1)

    def test_area_large(self):
        self.assertEqual(area(100, 200), 10000)

    def test_area_fractional(self):
        self.assertEqual(area(2.5, 4), 5)

    def test_area_small(self):
        self.assertAlmostEqual(area(0.1, 0.2), 0.01)

    def test_area_positive(self):
        self.assertGreater(area(5, 4), 0)

    def test_area_scaling(self):
        self.assertEqual(area(8, 6), 2 * area(4, 6))

    # Тесты периметра треугольника

    def test_perimeter_zero(self):
        self.assertEqual(perimeter(0, 0, 0), 0)

    def test_perimeter_normal(self):
        self.assertEqual(perimeter(3, 4, 5), 12)

    def test_perimeter_equal_sides(self):
        self.assertEqual(perimeter(5, 5, 5), 15)

    def test_perimeter_large(self):
        self.assertEqual(perimeter(100, 200, 300), 600)

    def test_perimeter_fractional(self):
        self.assertEqual(perimeter(1.5, 2.5, 3.5), 7.5)

    def test_perimeter_reverse(self):
        self.assertEqual(
            perimeter(3, 4, 5),
            perimeter(5, 4, 3)
        )

    def test_perimeter_order(self):
        self.assertEqual(
            perimeter(3, 4, 5),
            perimeter(4, 5, 3)
        )

    def test_perimeter_positive(self):
        self.assertGreater(perimeter(3, 4, 5), 0)


if __name__ == '__main__':
    unittest.main()

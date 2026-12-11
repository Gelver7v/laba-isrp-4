
import unittest
import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "laba_isrp_1")
)

from rectangle import area, perimeter


class RectangleTestCase(unittest.TestCase):

    # Тесты площади прямоугольника

    def test_zero_mul(self):
        self.assertEqual(area(10, 0), 0)

    def test_square_mul(self):
        self.assertEqual(area(10, 10), 100)

    def test_normal_mul(self):
        self.assertEqual(area(3, 4), 12)

    def test_fractional_mul(self):
        self.assertEqual(area(2.5, 4), 10)

    def test_reverse_mul(self):
        self.assertEqual(area(3, 5), area(5, 3))

    def test_large_mul(self):
        self.assertEqual(area(100, 200), 20000)

    def test_one_mul(self):
        self.assertEqual(area(1, 1), 1)

    def test_both_zero_mul(self):
        self.assertEqual(area(0, 0), 0)

    def test_small_mul(self):
        self.assertAlmostEqual(area(0.1, 0.2), 0.02)

    def test_area_positive(self):
        self.assertGreater(area(5, 5), 0)

    # Тесты периметра прямоугольника

    def test_zero_perimeter(self):
        self.assertEqual(perimeter(0, 0), 0)

    def test_normal_perimeter(self):
        self.assertEqual(perimeter(3, 4), 14)

    def test_square_perimeter(self):
        self.assertEqual(perimeter(5, 5), 20)

    def test_fractional_perimeter(self):
        self.assertEqual(perimeter(2.5, 3.5), 12)

    def test_reverse_perimeter(self):
        self.assertEqual(perimeter(3, 5), perimeter(5, 3))

    def test_large_perimeter(self):
        self.assertEqual(perimeter(100, 200), 600)

    def test_one_perimeter(self):
        self.assertEqual(perimeter(1, 1), 4)

    def test_one_side_zero_perimeter(self):
        self.assertEqual(perimeter(0, 5), 10)

    def test_perimeter_positive(self):
        self.assertGreater(perimeter(5, 5), 0)

    def test_perimeter_scaling(self):
        self.assertEqual(perimeter(10, 20), 2 * perimeter(5, 10))


if __name__ == '__main__':
    unittest.main()

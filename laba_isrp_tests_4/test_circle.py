
import unittest
import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "laba_isrp_1")
)

from circle import area, perimeter


class CircleTestCase(unittest.TestCase):

    # Тесты площади круга

    def test_area_zero(self):
        self.assertEqual(area(0), 0)

    def test_area_one(self):
        self.assertAlmostEqual(area(1), 3.141592653589793)

    def test_area_normal(self):
        self.assertAlmostEqual(area(3), 28.2743338823)

    def test_area_large(self):
        self.assertAlmostEqual(area(100), 31415.9265358979)

    def test_area_fractional(self):
        self.assertAlmostEqual(area(2.5), 19.6349540849)

    def test_area_small(self):
        self.assertAlmostEqual(area(0.1), 0.0314159265)

    def test_area_positive(self):
        self.assertGreater(area(5), 0)

    def test_area_scaling(self):
        self.assertAlmostEqual(area(4), 4 * area(2))

    # Тесты периметра круга

    def test_perimeter_zero(self):
        self.assertEqual(perimeter(0), 0)

    def test_perimeter_one(self):
        self.assertAlmostEqual(perimeter(1), 6.2831853072)

    def test_perimeter_normal(self):
        self.assertAlmostEqual(perimeter(3), 18.8495559215)

    def test_perimeter_large(self):
        self.assertAlmostEqual(perimeter(100), 628.3185307179)

    def test_perimeter_fractional(self):
        self.assertAlmostEqual(perimeter(2.5), 15.7079632679)

    def test_perimeter_small(self):
        self.assertAlmostEqual(perimeter(0.1), 0.6283185307)

    def test_perimeter_positive(self):
        self.assertGreater(perimeter(5), 0)

    def test_perimeter_scaling(self):
        self.assertAlmostEqual(perimeter(4), 2 * perimeter(2))


if __name__ == '__main__':
    unittest.main()

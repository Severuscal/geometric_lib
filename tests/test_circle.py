import unittest
import math
from circle import *


class CircleTestCase(unittest.TestCase):
    def test_area_zero(self):
        res = area(0)
        self.assertEqual(res, 0)

    def test_area_one(self):
        res = area(1)
        self.assertAlmostEqual(res, math.pi)

    def test_area_typical(self):
        res = area(5)
        self.assertAlmostEqual(res, 25 * math.pi)

    def test_area_float(self):
        res = area(2.5)
        self.assertAlmostEqual(res, 6.25 * math.pi)

    def test_perimeter_zero(self):
        res = perimeter(0)
        self.assertEqual(res, 0)

    def test_perimeter_one(self):
        res = perimeter(1)
        self.assertAlmostEqual(res, 2 * math.pi)

    def test_perimeter_typical(self):
        res = perimeter(5)
        self.assertAlmostEqual(res, 10 * math.pi)

    def test_perimeter_float(self):
        res = perimeter(2.5)
        self.assertAlmostEqual(res, 5 * math.pi)
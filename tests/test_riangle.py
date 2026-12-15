import unittest
from triangle import *


class TriangleTestCase(unittest.TestCase):
    def test_area_zero(self):
        res = area(0, 4)
        self.assertEqual(res, 0.0)

    def test_area_one_one(self):
        res = area(1, 1)
        self.assertEqual(res, 0.5)

    def test_area_typical(self):
        res = area(6, 4)
        self.assertEqual(res, 12.0)

    def test_area_float(self):
        res = area(2.5, 4)
        self.assertEqual(res, 5.0)

    def test_perimeter_zeros(self):
        res = perimeter(0, 0, 0)
        self.assertEqual(res, 0)

    def test_perimeter_equilateral(self):
        res = perimeter(5, 5, 5)
        self.assertEqual(res, 15)

    def test_perimeter_typical(self):
        res = perimeter(3, 4, 5)
        self.assertEqual(res, 12)

    def test_perimeter_float(self):
        res = perimeter(0.5, 1.5, 2.0)
        self.assertEqual(res, 4.0)
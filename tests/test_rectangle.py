import unittest
from rectangle import *


class RectangleTestCase(unittest.TestCase):
    def test_area_zero(self):
        res = area(10, 0)
        self.assertEqual(res, 0)

    def test_area_one_one(self):
        res = area(1, 1)
        self.assertEqual(res, 1)

    def test_area_typical(self):
        res = area(3, 4)
        self.assertEqual(res, 12)

    def test_area_float(self):
        res = area(2.5, 4)
        self.assertEqual(res, 10.0)

    def test_perimeter_zeros(self):
        res = perimeter(0, 0)
        self.assertEqual(res, 0)

    def test_perimeter_one_side_zero(self):
        res = perimeter(0, 5)
        self.assertEqual(res, 10)

    def test_perimeter_typical(self):
        res = perimeter(3, 4)
        self.assertEqual(res, 14)

    def test_perimeter_float(self):
        res = perimeter(2.5, 3.5)
        self.assertEqual(res, 12.0)
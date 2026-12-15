import unittest
from square import *


class SquareTestCase(unittest.TestCase):
    def test_area_zero(self):
        res = area(0)
        self.assertEqual(res, 0)

    def test_area_one(self):
        res = area(1)
        self.assertEqual(res, 1)

    def test_area_typical(self):
        res = area(5)
        self.assertEqual(res, 25)

    def test_area_float(self):
        res = area(2.5)
        self.assertEqual(res, 6.25)

    def test_perimeter_zero(self):
        res = perimeter(0)
        self.assertEqual(res, 0)

    def test_perimeter_one(self):
        res = perimeter(1)
        self.assertEqual(res, 4)

    def test_perimeter_typical(self):
        res = perimeter(5)
        self.assertEqual(res, 20)

    def test_perimeter_float(self):
        res = perimeter(2.5)
        self.assertEqual(res, 10.0)
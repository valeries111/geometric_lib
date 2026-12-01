import unittest
from math import pi

import circle
import rectangle
import square
import triangle


class TestCircle(unittest.TestCase):
    def test_area(self):
        self.assertAlmostEqual(circle.area(0), 0)
        self.assertAlmostEqual(circle.area(1), pi)
        self.assertAlmostEqual(circle.area(2), 4 * pi)

    def test_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(0), 0)
        self.assertAlmostEqual(circle.perimeter(1), 2 * pi)
        self.assertAlmostEqual(circle.perimeter(2), 4 * pi)


class TestSquare(unittest.TestCase):
    def test_area(self):
        self.assertEqual(square.area(0), 0)
        self.assertEqual(square.area(2), 4)
        self.assertEqual(square.area(5), 25)

    def test_perimeter(self):
        self.assertEqual(square.perimeter(0), 0)
        self.assertEqual(square.perimeter(2), 8)
        self.assertEqual(square.perimeter(5), 20)


class TestRectangle(unittest.TestCase):
    def test_area(self):
        self.assertEqual(rectangle.area(0, 5), 0)
        self.assertEqual(rectangle.area(2, 3), 6)
        self.assertEqual(rectangle.area(4, 5), 20)

    def test_perimeter(self):
        self.assertEqual(rectangle.perimeter(0, 0), 0)
        self.assertEqual(rectangle.perimeter(2, 3), 10)
        self.assertEqual(rectangle.perimeter(4, 5), 18)


class TestTriangle(unittest.TestCase):
    def test_area(self):
        self.assertEqual(triangle.area(0, 4), 0)
        self.assertEqual(triangle.area(3, 4), 6)
        self.assertEqual(triangle.area(5, 2), 5)

    def test_perimeter(self):
        self.assertEqual(triangle.perimeter(0, 0, 0), 0)
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)
        self.assertEqual(triangle.perimeter(2, 2, 2), 6)


if __name__ == "__main__":
    unittest.main()

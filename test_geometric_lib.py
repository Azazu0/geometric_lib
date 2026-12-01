import unittest
import circle
import square
import rectangle
import triangle

class CircleTestCase(unittest.TestCase):
    def test_zero_area(self):
        self.assertEqual(circle.area(0), 0)

    def test_normal_area(self):
        self.assertAlmostEqual(circle.area(5), 78.53981633974483)

    def test_zero_perimeter(self):
        self.assertEqual(circle.perimeter(0), 0)

    def test_normal_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(5), 31.41592653589793)


class SquareTestCase(unittest.TestCase):
    def test_zero_area(self):
        self.assertEqual(square.area(0), 0)

    def test_normal_area(self):
        self.assertEqual(square.area(4), 16)

    def test_zero_perimeter(self):
        self.assertEqual(square.perimeter(0), 0)

    def test_normal_perimeter(self):
        self.assertEqual(square.perimeter(4), 16)


class RectangleTestCase(unittest.TestCase):
    def test_zero_area(self):
        self.assertEqual(rectangle.area(10, 0), 0)

    def test_normal_area(self):
        self.assertEqual(rectangle.area(5, 4), 20)

    def test_zero_perimeter(self):
        self.assertEqual(rectangle.perimeter(0, 0), 0)

    def test_normal_perimeter(self):
        self.assertEqual(rectangle.perimeter(5, 4), 18)


class TriangleTestCase(unittest.TestCase):
    def test_zero_area(self):
        self.assertEqual(triangle.area(10, 0), 0)

    def test_normal_area(self):
        self.assertEqual(triangle.area(10, 5), 25)

    def test_zero_perimeter(self):
        self.assertEqual(triangle.perimeter(0, 0, 0), 0)

    def test_normal_perimeter(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)


if __name__ == '__main__':
    unittest.main()

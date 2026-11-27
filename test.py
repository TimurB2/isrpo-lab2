import math
import sys
import unittest
import circle
import rectangle
import square
import triangle


class CircleTestCase(unittest.TestCase):
    def test_area_zero(self):
        res = circle.area(0)
        self.assertEqual(res, 0)

    def test_area_positive(self):
        res = circle.area(5)
        self.assertAlmostEqual(res, math.pi * 25)

    def test_area_float(self):
        res = circle.area(2.5)
        self.assertAlmostEqual(res, math.pi * 6.25)

    @unittest.expectedFailure
    def test_area_negative(self):
        with self.assertRaises(ValueError):
            circle.area(-5)

    def test_area_string(self):
        with self.assertRaises(TypeError):
            circle.area("5")

    @unittest.expectedFailure
    def test_area_bool(self):
        with self.assertRaises(TypeError):
            circle.area(True)

    def test_perimeter_zero(self):
        res = circle.perimeter(0)
        self.assertEqual(res, 0)

    def test_perimeter_positive(self):
        res = circle.perimeter(5)
        self.assertAlmostEqual(res, 2 * math.pi * 5)

    def test_perimeter_float(self):
        res = circle.perimeter(2.5)
        self.assertAlmostEqual(res, 2 * math.pi * 2.5)

    @unittest.expectedFailure
    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            circle.perimeter(-5)

    def test_perimeter_string(self):
        with self.assertRaises(TypeError):
            circle.perimeter("5")

    @unittest.expectedFailure
    def test_perimeter_bool(self):
        with self.assertRaises(TypeError):
            circle.perimeter(True)


class RectangleTestCase(unittest.TestCase):
    def test_area_zero(self):
        res = rectangle.area(10, 0)
        self.assertEqual(res, 0)

    def test_area_square(self):
        res = rectangle.area(10, 10)
        self.assertEqual(res, 100)

    def test_area_positive(self):
        res = rectangle.area(5, 3)
        self.assertEqual(res, 15)

    def test_area_float(self):
        res = rectangle.area(2.5, 4.0)
        self.assertAlmostEqual(res, 10.0)

    @unittest.expectedFailure
    def test_area_negative(self):
        with self.assertRaises(ValueError):
            rectangle.area(-5, 3)

    @unittest.expectedFailure
    def test_area_string(self):
        with self.assertRaises(TypeError):
            rectangle.area("5", 3)

    @unittest.expectedFailure
    def test_area_bool(self):
        with self.assertRaises(TypeError):
            rectangle.area(True, 5)

    def test_perimeter_zero(self):
        res = rectangle.perimeter(0, 0)
        self.assertEqual(res, 0)

    def test_perimeter_positive(self):
        res = rectangle.perimeter(5, 3)
        self.assertEqual(res, 16)

    def test_perimeter_square(self):
        res = rectangle.perimeter(10, 10)
        self.assertEqual(res, 40)

    def test_perimeter_float(self):
        res = rectangle.perimeter(2.5, 3.5)
        self.assertAlmostEqual(res, 12.0)

    @unittest.expectedFailure
    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            rectangle.perimeter(-5, 3)

    @unittest.expectedFailure
    def test_perimeter_string(self):
        with self.assertRaises(TypeError):
            rectangle.perimeter("5", "3")

    @unittest.expectedFailure
    def test_perimeter_bool(self):
        with self.assertRaises(TypeError):
            rectangle.perimeter(True, False)


class SquareTestCase(unittest.TestCase):
    def test_area_zero(self):
        res = square.area(0)
        self.assertEqual(res, 0)

    def test_area_positive(self):
        res = square.area(4)
        self.assertEqual(res, 16)

    def test_area_float(self):
        res = square.area(2.5)
        self.assertAlmostEqual(res, 6.25)

    @unittest.expectedFailure
    def test_area_negative(self):
        with self.assertRaises(ValueError):
            square.area(-4)

    def test_area_string(self):
        with self.assertRaises(TypeError):
            square.area("4")

    @unittest.expectedFailure
    def test_area_bool(self):
        with self.assertRaises(TypeError):
            square.area(True)

    def test_perimeter_zero(self):
        res = square.perimeter(0)
        self.assertEqual(res, 0)

    def test_perimeter_positive(self):
        res = square.perimeter(4)
        self.assertEqual(res, 16)

    def test_perimeter_float(self):
        res = square.perimeter(2.5)
        self.assertAlmostEqual(res, 10.0)

    @unittest.expectedFailure
    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            square.perimeter(-4)

    @unittest.expectedFailure
    def test_perimeter_string(self):
        with self.assertRaises(TypeError):
            square.perimeter("4")

    @unittest.expectedFailure
    def test_perimeter_bool(self):
        with self.assertRaises(TypeError):
            square.perimeter(True)


class TriangleTestCase(unittest.TestCase):
    def test_area_zero(self):
        res = triangle.area(10, 0)
        self.assertEqual(res, 0)

    def test_area_positive(self):
        res = triangle.area(6, 4)
        self.assertEqual(res, 12)

    def test_area_float(self):
        res = triangle.area(2.5, 3.0)
        self.assertAlmostEqual(res, 3.75)

    @unittest.expectedFailure
    def test_area_negative(self):
        with self.assertRaises(ValueError):
            triangle.area(-6, 4)

    def test_area_string(self):
        with self.assertRaises(TypeError):
            triangle.area("6", 4)

    @unittest.expectedFailure
    def test_area_bool(self):
        with self.assertRaises(TypeError):
            triangle.area(True, 4)

    def test_perimeter_zero(self):
        res = triangle.perimeter(0, 0, 0)
        self.assertEqual(res, 0)

    def test_perimeter_positive(self):
        res = triangle.perimeter(3, 4, 5)
        self.assertEqual(res, 12)

    def test_perimeter_float(self):
        res = triangle.perimeter(1.5, 2.5, 3.0)
        self.assertAlmostEqual(res, 7.0)

    @unittest.expectedFailure
    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(-3, 4, 5)

    @unittest.expectedFailure
    def test_perimeter_string(self):
        with self.assertRaises(TypeError):
            triangle.perimeter("3", "4", "5")

    @unittest.expectedFailure
    def test_perimeter_bool(self):
        with self.assertRaises(TypeError):
            triangle.perimeter(True, True, True)


class DualOutput:
    def __init__(self, file):
        self.file = file
        self.console = sys.stderr

    def write(self, text):
        self.console.write(text)
        self.file.write(text)

    def flush(self):
        self.console.flush()
        self.file.flush()


if __name__ == '__main__':
    with open('test.log', 'w', encoding='utf-8') as f:
        runner = unittest.TextTestRunner(stream=DualOutput(f), verbosity=2)
        unittest.main(testRunner=runner)
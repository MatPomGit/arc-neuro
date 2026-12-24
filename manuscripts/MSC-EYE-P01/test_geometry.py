import unittest
from math import atan, degrees

from geometry import errors


class GeometryTests(unittest.TestCase):
    def test_center_and_off_axis(self):
        args = ((0.1, 0.1), (0, 0), 400)
        origin = errors((0, 0), (100, 0), *args)
        edge = errors((500, 0), (600, 0), *args)
        self.assertEqual(origin[0], edge[0])
        self.assertAlmostEqual(origin[1], degrees(atan(10 / 400)))
        self.assertAlmostEqual(edge[1], degrees(atan(60 / 400) - atan(50 / 400)))
        self.assertLess(edge[1], origin[1])
        self.assertEqual(errors((500, 0), (500, 0), *args), (0, 0))

    def test_invalid_geometry(self):
        for distance in (0, -1, float("nan")):
            with self.assertRaises(ValueError):
                errors((0, 0), (100, 0), (0.1, 0.1), (0, 0), distance)


    def test_anisotropic_scale(self):
        args = ((0.1, 0.2), (0, 0), 400)
        self.assertAlmostEqual(errors((0, 0), (100, 0), *args)[1], degrees(atan(10 / 400)))
        self.assertAlmostEqual(errors((0, 0), (0, 100), *args)[1], degrees(atan(20 / 400)))

    def test_symmetry(self):
        args = ((0.1, 0.2), (12, 34), 400)
        a, b = (100, 200), (300, 400)
        for forward, reverse in zip(errors(a, b, *args), errors(b, a, *args)):
            self.assertAlmostEqual(forward, reverse)

    def test_shifted_eye_projection(self):
        original = errors((0, 0), (100, 50), (0.1, 0.2), (0, 0), 400)
        shifted = errors((20, 30), (120, 80), (0.1, 0.2), (20, 30), 400)
        self.assertEqual(original, shifted)

    def test_invalid_scales_and_coordinates(self):
        for scales in ((0, 0.1), (0.1, -1), (float("inf"), 0.1)):
            with self.assertRaises(ValueError):
                errors((0, 0), (100, 0), scales, (0, 0), 400)
        for point in ((float("nan"), 0), (0, float("inf"))):
            with self.assertRaises(ValueError):
                errors(point, (100, 0), (0.1, 0.1), (0, 0), 400)

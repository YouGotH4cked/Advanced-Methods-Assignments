import unittest
from maths_frameworks.grid_math import (
    attenuation_factor,
    create_linspace,
    create_meshgrid,
    euclidean_distance,
)


class TestGridMath(unittest.TestCase):
    """
    Unit test suite for grid generation, Euclidean distance, and wave attenuation utilities.
    """

    def test_create_linspace(self):
        """Tests evenly spaced vector generation and invalid sample counts."""
        result = create_linspace(0.0, 10.0, 5)
        self.assertEqual(result, [0.0, 2.5, 5.0, 7.5, 10.0])

        with self.assertRaises(ValueError):
            create_linspace(0.0, 10.0, 1)

    def test_create_meshgrid(self):
        """Tests 2D coordinate grid construction and empty vector validation."""
        x_grid, y_grid = create_meshgrid([0.0, 1.0], [-2.0, 2.0])
        self.assertEqual(x_grid, [[0.0, 1.0], [0.0, 1.0]])
        self.assertEqual(y_grid, [[-2.0, -2.0], [2.0, 2.0]])

        with self.assertRaises(ValueError):
            create_meshgrid([], [1.0, 2.0])

    def test_euclidean_distance(self):
        """Tests distance calculation, zero-distance clamping, and threshold validation."""
        self.assertAlmostEqual(euclidean_distance(0.0, 0.0, 3.0, 4.0), 5.0)
        self.assertAlmostEqual(euclidean_distance(1.0, 1.0, 1.0, 1.0, min_dist=1e-4), 1e-4)

        with self.assertRaises(ValueError):
            euclidean_distance(0.0, 0.0, 1.0, 1.0, min_dist=0.0)

    def test_attenuation_factor(self):
        """Tests 1 / sqrt(r) attenuation and non-positive distance validation."""
        self.assertAlmostEqual(attenuation_factor(4.0), 0.5)

        with self.assertRaises(ValueError):
            attenuation_factor(0.0)


if __name__ == "__main__":
    unittest.main()
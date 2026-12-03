"""Tests for the Lane–Emden equation."""

import unittest
import numpy as np

from pystar.lane_emden import (
    lane_emden_rhs,
    initial_conditions,
    solve_lane_emden,
)


class TestLaneEmden(unittest.TestCase):

    def test_derivatives(self):
        state = np.array([1.0, 0.0])
        result = lane_emden_rhs(1.0, state, 1)

        np.testing.assert_allclose(result, [0.0, -1.0])

    def test_initial_conditions(self):
        xi = 0.1
        result = initial_conditions(xi, 0)

        expected = [1 - xi**2 / 6, -xi / 3]

        np.testing.assert_allclose(result, expected)

    def test_analytical_solution(self):
        xi, theta, phi = solve_lane_emden(n=1)
        expected = np.sin(xi) / xi

        np.testing.assert_allclose(
            theta, expected, rtol=0, atol=1e-6
        )

    def test_stellar_surface(self):
        xi, theta, phi = solve_lane_emden(n=1, xi_max=4.0)

        self.assertAlmostEqual(xi[-1], np.pi, places=4)
        self.assertEqual(theta[-1], 0.0)

    def test_n0_solution(self):
        xi, theta, phi = solve_lane_emden(n=0)
        expected = 1 - xi**2 / 6

        np.testing.assert_allclose(
            theta, expected, rtol=0, atol=1e-6
        )

    def test_n5_solution(self):
        xi, theta, phi = solve_lane_emden(n=5)
        expected = 1 / np.sqrt(1 + xi**2 / 3)

        np.testing.assert_allclose(
            theta, expected, rtol=0, atol=1e-6
        )

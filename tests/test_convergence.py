"""Tests for numerical convergence."""

import unittest
import numpy as np

from pystar.lane_emden import solve_lane_emden


class TestConvergence(unittest.TestCase):

    def calculate_error(self, h, method):
        xi, theta, phi = solve_lane_emden(
            n=1, h=h, method=method
        )

        exact = np.sin(xi) / xi
        return np.max(np.abs(theta - exact))

    def test_euler_convergence(self):
        coarse = self.calculate_error(0.1, "euler")
        fine = self.calculate_error(0.05, "euler")

        self.assertTrue(1.8 < coarse / fine < 2.2)

    def test_rk4_convergence(self):
        coarse = self.calculate_error(0.1, "rk4")
        fine = self.calculate_error(0.05, "rk4")

        self.assertTrue(14 < coarse / fine < 18)


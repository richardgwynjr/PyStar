"""Tests for invalid solver inputs."""

import unittest

from pystar.lane_emden import solve_lane_emden


class TestInputValidation(unittest.TestCase):

    def test_invalid_index(self):
        with self.assertRaises(ValueError):
            solve_lane_emden(n=-1)

    def test_invalid_step_size(self):
        with self.assertRaises(ValueError):
            solve_lane_emden(n=1, h=0)

    def test_invalid_radius(self):
        with self.assertRaises(ValueError):
            solve_lane_emden(n=1, xi_max=0)

    def test_invalid_method(self):
        with self.assertRaises(ValueError):
            solve_lane_emden(n=1, method="unknown")


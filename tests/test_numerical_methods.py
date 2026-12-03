"""Tests for PyStar's numerical methods."""

import unittest
import math

from pystar.numerical_methods import euler_step, rk4_step


class TestEuler(unittest.TestCase):

    def test_euler_step(self):
        def derivative(x, y):
            return y

        result = euler_step(derivative, 0, 1, 0.1)

        self.assertAlmostEqual(result, 1.1)


class TestRK4(unittest.TestCase):

    def test_rk4_step(self):
        def derivative(x, y):
            return y

        result = rk4_step(derivative, 0, 1, 0.1)
        expected = math.exp(0.1)

        self.assertAlmostEqual(result, expected, places=6)

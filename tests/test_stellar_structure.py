"""Tests for physical stellar properties."""

import unittest
import numpy as np

from pystar.stellar_structure import (
    density_profile,
    pressure_profile,
    radius_profile,
    mass_profile,
)


class TestStellarStructure(unittest.TestCase):

    def test_density(self):
        theta = np.array([1.0, 0.5, 0.0])
        result = density_profile(theta, 1, 1000)

        np.testing.assert_allclose(result, [1000, 500, 0])

    def test_pressure(self):
        theta = np.array([1.0, 0.0])
        result = pressure_profile(theta, 1, 1000, 2)

        np.testing.assert_allclose(result, [2e6, 0])

    def test_central_radius(self):
        self.assertEqual(radius_profile(0, 1, 1000, 2), 0)

    def test_central_mass(self):
        self.assertEqual(mass_profile(0, 0, 1, 1000, 2), 0)


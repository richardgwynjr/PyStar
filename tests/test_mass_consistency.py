"""Independent validation of stellar mass."""

import unittest
import numpy as np

from pystar.lane_emden import solve_lane_emden
from pystar.stellar_structure import (
    density_profile,
    radius_profile,
    mass_profile,
)


class TestMassConsistency(unittest.TestCase):

    def test_integrated_mass(self):
        n = 1.5
        rho_c = 1e5
        K = 1e8

        xi, theta, phi = solve_lane_emden(n, xi_max=5.0)

        self.assertEqual(theta[-1], 0.0)

        radius = radius_profile(xi, n, rho_c, K)
        density = density_profile(theta, n, rho_c)
        mass = mass_profile(xi, phi, n, rho_c, K)

        # Include the stellar center
        radius = np.insert(radius, 0, 0.0)
        density = np.insert(density, 0, rho_c)

        # Independently integrate the density
        integrand = 4 * np.pi * radius**2 * density
        integrated_mass = np.trapezoid(integrand, radius)

        np.testing.assert_allclose(
            integrated_mass, mass[-1], rtol=1e-4
        )


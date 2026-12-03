"""Physical properties of polytropic stars."""

import numpy as np


def density_profile(theta, n, rho_c):
    """Calculate the stellar density profile."""
    return rho_c * np.asarray(theta)**n


def pressure_profile(theta, n, rho_c, K):
    """Calculate the stellar pressure profile."""
    density = density_profile(theta, n, rho_c)
    return K * density**(1 + 1 / n)

G = 6.67430e-11  # Gravitational constant (SI units)


def length_scale(n, rho_c, K):
    """Calculate the characteristic stellar length scale."""
    return np.sqrt(
        (n + 1) * K * rho_c**(1 / n - 1)
        / (4 * np.pi * G)
    )


def radius_profile(xi, n, rho_c, K):
    """Convert dimensionless radius to meters."""
    alpha = length_scale(n, rho_c, K)
    return alpha * np.asarray(xi)


def mass_profile(xi, phi, n, rho_c, K):
    """Calculate enclosed stellar mass in kilograms."""
    alpha = length_scale(n, rho_c, K)
    return -4 * np.pi * alpha**3 * rho_c * xi**2 * phi


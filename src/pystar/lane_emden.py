"""Lane–Emden equation for polytropic stellar models."""

import numpy as np

from .numerical_methods import euler_step, rk4_step


def lane_emden_rhs(xi, state, n):
    """Calculate the Lane–Emden derivatives."""
    theta, phi = state

    dtheta_dxi = phi
    dphi_dxi = -2 * phi / xi - max(theta, 0.0)**n

    return np.array([dtheta_dxi, dphi_dxi])


def initial_conditions(xi, n):
    """Calculate initial conditions near the center."""
    theta = 1 - xi**2 / 6 + n * xi**4 / 120
    phi = -xi / 3 + n * xi**3 / 30

    return np.array([theta, phi])


def solve_lane_emden(n, xi_max=2.0, h=0.01, method="rk4"):
    """Solve the Lane–Emden equation."""
    xi_start = 1e-4

    # Validate input parameters
    if not np.isfinite(n) or n < 0:
        raise ValueError("Polytropic index must be finite and nonnegative.")

    if not np.isfinite(h) or h <= 0:
        raise ValueError("Step size must be finite and positive.")

    if not np.isfinite(xi_max) or xi_max <= xi_start:
        raise ValueError("Maximum radius must exceed the starting radius.")

    methods = {
        "euler": euler_step,
        "rk4": rk4_step,
    }

    if method not in methods:
        raise ValueError("Choose 'euler' or 'rk4'.")

    step = methods[method]

    steps = int(np.ceil((xi_max - xi_start) / h))
    xi = np.linspace(xi_start, xi_max, steps + 1)

    states = np.zeros((steps + 1, 2))
    states[0] = initial_conditions(xi_start, n)

    def derivative(x, state):
        return lane_emden_rhs(x, state, n)

    for i in range(steps):
        step_size = xi[i + 1] - xi[i]

        states[i + 1] = step(
            derivative, xi[i], states[i], step_size
        )

        # Detect the stellar surface
        if states[i + 1, 0] <= 0:
            fraction = states[i, 0] / (
                states[i, 0] - states[i + 1, 0]
            )

            xi[i + 1] = xi[i] + fraction * step_size

            states[i + 1] = states[i] + fraction * (
                states[i + 1] - states[i]
            )

            states[i + 1, 0] = 0.0

            xi = xi[:i + 2]
            states = states[:i + 2]
            break

    return xi, states[:, 0], states[:, 1]

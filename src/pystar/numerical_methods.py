"""Numerical methods for PyStar."""


def euler_step(f, x, y, h):
    """Advance the solution by one Euler step."""
    return y + h * f(x, y)

def rk4_step(f, x, y, h):
    """Advance the solution by one RK4 step."""
    k1 = f(x, y)
    k2 = f(x + h / 2, y + h * k1 / 2)
    k3 = f(x + h / 2, y + h * k2 / 2)
    k4 = f(x + h, y + h * k3)

    return y + h * (k1 + 2*k2 + 2*k3 + k4) / 6


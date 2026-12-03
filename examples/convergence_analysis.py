"""Compare the convergence of Euler and RK4."""

import numpy as np
import matplotlib.pyplot as plt

from pystar.lane_emden import solve_lane_emden

step_sizes = [0.1, 0.05, 0.025, 0.0125, 0.00625]

for method in ["euler", "rk4"]:
    errors = []
    actual_steps = []

    for h in step_sizes:
        xi, theta, phi = solve_lane_emden(
            n=1, h=h, method=method
        )

        exact = np.sin(xi) / xi
        error = np.max(np.abs(theta - exact))

        errors.append(error)
        actual_steps.append(xi[1] - xi[0])
    # Calculate the observed convergence order
    order = np.polyfit(
        np.log(actual_steps), np.log(errors), 1
    )[0]

    print(f"{method.upper()} convergence order: {order:.4f}")
    plt.loglog(actual_steps, errors, "o-",
               label=method.upper())

plt.xlabel("Step size")
plt.ylabel("Maximum absolute error")
plt.title("Numerical Convergence Analysis")
plt.legend()
plt.grid(True, which="both", alpha=0.3)
plt.tight_layout()

plt.savefig("figures/convergence_analysis.png", dpi=300)
plt.show()


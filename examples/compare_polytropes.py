"""Compare stellar models with different polytropic indices."""

import matplotlib.pyplot as plt

from pystar.lane_emden import solve_lane_emden

for n in [1, 1.5, 3]:
    xi, theta, phi = solve_lane_emden(n, xi_max=10.0)

    plt.plot(xi, theta, label=f"n = {n}")

plt.xlabel("Dimensionless radius")
plt.ylabel("Theta")
plt.title("Comparison of Polytropic Models")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig("figures/compare_polytropes.png", dpi=300)
plt.show()


"""Plot a numerical Lane–Emden solution."""

import numpy as np
import matplotlib.pyplot as plt

from pystar.lane_emden import solve_lane_emden

# Calculate numerical and analytical solutions
xi, theta, phi = solve_lane_emden(n=1)
theta_exact = np.sin(xi) / xi

# Plot both solutions
plt.plot(xi, theta, label="Numerical (RK4)")
plt.plot(xi, theta_exact, "--", label="Analytical")

plt.xlabel("Dimensionless radius")
plt.ylabel("Theta")
plt.title("Lane–Emden Solution (n = 1)")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

# Save and display the figure
plt.savefig("figures/basic_model.png", dpi=300)
plt.show()

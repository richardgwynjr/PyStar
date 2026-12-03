"""Generate a physical polytropic stellar model."""

import matplotlib.pyplot as plt

from pystar.lane_emden import solve_lane_emden
from pystar.stellar_structure import (
    density_profile,
    pressure_profile,
    radius_profile,
    mass_profile,
)

# Model parameters (SI units)
n = 1.5
rho_c = 1e5
K = 1e8

# Solve the Lane–Emden equation
xi, theta, phi = solve_lane_emden(n, xi_max=5.0)

if theta[-1] != 0:
    raise RuntimeError("Stellar surface not reached.")

# Calculate physical properties
radius = radius_profile(xi, n, rho_c, K)
density = density_profile(theta, n, rho_c)
pressure = pressure_profile(theta, n, rho_c, K)
mass = mass_profile(xi, phi, n, rho_c, K)

# Solar reference values (SI units)
M_sun = 1.98847e30
R_sun = 6.957e8

# Calculate total stellar properties
total_mass = mass[-1]
total_radius = radius[-1]

# Display results
print("Stellar Model Results")
print(f"Polytropic index: {n}")
print(f"Mass: {total_mass / M_sun:.4f} solar masses")
print(f"Radius: {total_radius / R_sun:.4f} solar radii")

# Generate plots
fig, axes = plt.subplots(3, 1, figsize=(8, 10))

axes[0].plot(radius, density)
axes[0].set_ylabel("Density (kg/m³)")

axes[1].plot(radius, pressure)
axes[1].set_ylabel("Pressure (Pa)")

axes[2].plot(radius, mass)
axes[2].set_ylabel("Enclosed mass (kg)")

for ax in axes:
    ax.set_xlabel("Radius (m)")
    ax.grid(alpha=0.3)

fig.suptitle("Polytropic Stellar Structure (n = 1.5)")
fig.tight_layout()

plt.savefig("figures/stellar_model.png", dpi=300)
plt.show()


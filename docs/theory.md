# Stellar Structure Theory

## Overview

PyStar models spherically symmetric, nonrotating stars
under Newtonian hydrostatic equilibrium.

## Governing Equations

### Hydrostatic Equilibrium

$$
\frac{dP}{dr}=-\frac{Gm\rho}{r^2}
$$

The outward pressure-gradient force balances inward gravity.

### Mass Conservation

$$
\frac{dm}{dr}=4\pi r^2\rho
$$

Enclosed mass increases with radial distance.

### Polytropic Equation of State

$$
P=K\rho^{1+1/n}
$$

This relates pressure to density for a polytropic index n > 0.

## Lane–Emden Equation

Combining the governing equations gives:

$$
\frac{d^2\theta}{d\xi^2}
+\frac{2}{\xi}\frac{d\theta}{d\xi}
+\theta^n=0
$$

The central conditions are:

$$
\theta(0)=1,\qquad \theta'(0)=0
$$

The first zero of theta defines the surface of a
finite-radius polytrope.

## Physical Properties

PyStar calculates:

- Radial density
- Radial pressure
- Enclosed mass
- Stellar radius

## Model Limitations

PyStar does not model nuclear reactions, energy transport,
rotation, magnetic fields, relativistic effects, or
stellar evolution.

## Reference

Gezerlis, A. (2023). Numerical Methods in Physics with
Python (2nd ed.). Cambridge University Press.

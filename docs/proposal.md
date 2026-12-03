# PyStar: Numerical Modeling of Stellar Structure

## Project Objective

PyStar is a Python-based computational physics tool
designed to investigate the internal structure of
polytropic stars using numerical methods.

## Scientific Background

The project models stellar structure using hydrostatic
equilibrium, mass conservation, and a polytropic equation
of state. These equations are combined to obtain the
Lane–Emden equation.

## Computational Methods

The Lane–Emden equation is solved using:

- Euler's method
- Fourth-order Runge–Kutta (RK4)
- Taylor series initialization
- Linear interpolation for surface detection

NumPy and Matplotlib are used for numerical calculations
and scientific visualization.

## Validation Strategy

Numerical results are validated against analytical
solutions, independent mass integration, and theoretical
convergence rates.

## Expected Results

PyStar will calculate and visualize stellar density,
pressure, enclosed mass, and radius while demonstrating
the accuracy of different numerical methods.

## Deliverables

- Public GitHub repository
- Installable Python package
- Automated validation tests
- Scientific visualizations
- Technical report
- Final presentation

## Reference

Gezerlis, A. (2023). Numerical Methods in Physics
with Python (2nd ed.). Cambridge University Press.

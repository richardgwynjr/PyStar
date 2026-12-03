# Numerical Methods

## Euler's Method

Euler's method advances the solution using the slope
at the current point.

$$
y_{i+1}=y_i+hf(x_i,y_i)
$$

Euler's method has a global error of O(h).

## Fourth-Order Runge–Kutta (RK4)

RK4 evaluates four slopes per step to improve accuracy.
It is PyStar's default numerical method.

RK4 has a global error of O(h⁴) for sufficiently
smooth problems.

## Initial Conditions

A Taylor series expansion is used near the stellar
center to avoid division by zero.

## Surface Detection

Linear interpolation estimates the first zero of the
Lane–Emden solution, which defines the stellar surface
for finite-radius models.

## Numerical Validation

PyStar uses the following validation techniques:

- Analytical solutions for n = 0, 1, and 5.
- Stellar surface verification.
- Independent mass integration.
- Step-size convergence analysis.
- Automated input validation tests.

## Limitations

Numerical accuracy depends on step size.
Surface interpolation introduces additional error.
Models with n >= 5 have no finite stellar surface.

## Reference

Gezerlis, A. (2023). Numerical Methods in Physics with
Python (2nd ed.). Cambridge University Press.

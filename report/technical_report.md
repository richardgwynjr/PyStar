# PyStar: Numerical Modeling of Polytropic Stellar Structure

**Author:** Richard (RJ) Gwyn Jr

**Course:** Computational Physics

## Abstract

PyStar is a Python-based computational physics tool
for investigating polytropic stellar structure.
The Lane–Emden equation is solved using Euler's
method and fourth-order Runge–Kutta integration.

Measured convergence orders of 1.0129 and 4.0311
agree closely with theoretical predictions.
An illustrative stellar model with a polytropic
index of 1.5 produces a mass of 0.8827 solar masses
and a radius of 0.4209 solar radii.

All 19 automated validation tests passed. These
results demonstrate the effectiveness of numerical
methods for modeling polytropic stellar structure
within the assumptions of the model.

## 1. Introduction

Understanding the internal structure of stars is a
fundamental problem in astrophysics. Stellar structure
depends on the balance between gravity and pressure.

Polytropic models simplify this problem by establishing
a mathematical relationship between pressure and density.
The resulting Lane–Emden equation describes the
dimensionless structure of a polytropic star.

The objective of PyStar is to develop a computational
tool that solves this equation numerically, calculates
physical stellar properties, and investigates the
accuracy of different numerical methods.

The project combines astrophysics, numerical analysis,
scientific visualization, and reproducible software
development.
## 2. Theoretical Background

### 2.1 Hydrostatic Equilibrium

A stable, nonrotating star maintains equilibrium
between gravity and the pressure-gradient force:

$$
\frac{dP}{dr}=-\frac{Gm(r)\rho(r)}{r^2}
$$

Mass conservation is expressed as:

$$
\frac{dm}{dr}=4\pi r^2\rho(r)
$$

Here, P is pressure, G is the gravitational constant,
m is enclosed mass, and rho is density.

### 2.2 Polytropic Equation of State

Pressure and density are related through:

$$
P=K\rho^{1+1/n}
$$

where K is the polytropic constant and n > 0
is the polytropic index.

Combining hydrostatic equilibrium and mass
conservation gives:

$$
\frac{1}{r^2}\frac{d}{dr}
\left(\frac{r^2}{\rho}\frac{dP}{dr}\right)
=-4\pi G\rho
$$

### 2.3 Dimensionless Transformation

Introduce the dimensionless variables:

$$
\rho=\rho_c\theta^n
$$

$$
r=\alpha\xi
$$

where rho_c is the central density and

$$
\alpha=\sqrt{
\frac{(n+1)K}{4\pi G}
\rho_c^{1/n-1}
}
$$

Substituting these expressions produces the
Lane–Emden equation:

$$
\frac{1}{\xi^2}\frac{d}{d\xi}
\left(\xi^2\frac{d\theta}{d\xi}\right)
+\theta^n=0
$$

The central boundary conditions are:

$$
\theta(0)=1,\qquad\theta'(0)=0
$$

### 2.4 Physical Stellar Properties

For a finite-radius polytrope, the first zero
of theta occurs at xi_1.

The stellar radius is:

$$
R=\alpha\xi_1
$$

The total stellar mass is:

$$
M=-4\pi\alpha^3\rho_c
\xi_1^2\theta'(\xi_1)
$$

These relationships allow dimensionless numerical
solutions to be converted into physical stellar
properties.
## 3. Computational Methods

### 3.1 First-Order System

The second-order Lane–Emden equation is converted
into two first-order differential equations:

$$
\frac{d\theta}{d\xi}=\phi
$$

$$
\frac{d\phi}{d\xi}=-\frac{2\phi}{\xi}-\theta^n
$$

### 3.2 Taylor Series Initialization

To avoid the singularity at the stellar center,
integration begins at a small positive radius,
xi = 0.0001.

The initial conditions are calculated using:

$$
\theta(\xi)\approx1-\frac{\xi^2}{6}
+\frac{n\xi^4}{120}
$$

$$
\phi(\xi)\approx-\frac{\xi}{3}
+\frac{n\xi^3}{30}
$$

### 3.3 Numerical Integration

PyStar implements Euler's method and the fourth-order
Runge–Kutta method (RK4).

Euler's method has a theoretical global error of
O(h), whereas RK4 has a theoretical global error
of O(h⁴) for sufficiently smooth solutions.

RK4 is selected as the default solver because of
its greater numerical accuracy.

### 3.4 Surface Detection

Integration terminates when theta reaches or crosses
zero. Linear interpolation estimates the location
of the stellar surface between numerical steps.

### 3.5 Software Implementation

PyStar is implemented in Python using NumPy for
numerical calculations and Matplotlib for scientific
visualization.

The software separates numerical algorithms,
Lane–Emden integration, physical calculations,
and automated validation into independent modules
to improve readability and maintainability.
## 4. Results and Validation

### 4.1 Physical Stellar Model

A stellar model was calculated using the following
input parameters:

- Polytropic index: n = 1.5
- Central density: 100,000 kg/m³
- Polytropic constant: K = 100,000,000 (SI units)

The resulting stellar properties were:

| Property | Numerical Result |
|---|---:|
| Stellar mass | 0.8827 solar masses |
| Stellar radius | 0.4209 solar radii |

![Stellar structure profiles](../figures/stellar_model.png)

Figure 1. Radial profiles of density, pressure,
and enclosed mass.

### 4.2 Numerical Convergence

The numerical solutions were compared against the
analytical Lane–Emden solution for n = 1.

| Method | Theoretical Order | Measured Order |
|---|---:|---:|
| Euler | 1 | 1.0129 |
| RK4 | 4 | 4.0311 |

![Convergence analysis](../figures/convergence_analysis.png)

Figure 2. Numerical error as a function of step size.

The measured convergence orders closely agree with
theoretical predictions.

### 4.3 Automated Validation

All 19 automated tests passed in 0.048 seconds.

Validation included analytical solutions, numerical
integration, stellar surface detection, physical
property calculations, convergence analysis, and
invalid input handling.

These results support the accuracy and reliability
of PyStar within the tested conditions.
## 5. Discussion and Limitations

### 5.1 Interpretation of Results

The numerical convergence results demonstrate that
RK4 provides greater accuracy than Euler's method
for the tested Lane–Emden problem.

The calculated stellar profiles demonstrate the
physical relationship between gravity, pressure,
density, and enclosed mass.

The successful validation tests provide confidence
in the numerical implementation.

### 5.2 Model Limitations

PyStar makes several simplifying assumptions:

- Spherical symmetry
- Newtonian gravity
- Hydrostatic equilibrium
- A polytropic equation of state
- No rotation or magnetic fields
- No nuclear reactions or stellar evolution

Numerical errors arise from finite step sizes,
Taylor series truncation, and linear interpolation
of the stellar surface.

Consequently, PyStar is an educational stellar
structure model rather than a comprehensive
stellar evolution simulator.

### 5.3 Future Improvements

Potential improvements include:

- Adaptive step-size integration
- More accurate stellar surface detection
- Realistic equations of state
- Relativistic stellar structure
- Comparison with observational stellar data
## 6. Conclusion

PyStar successfully demonstrates the application of
numerical methods to polytropic stellar structure.

The Lane–Emden equation was solved using Euler's
method and fourth-order Runge–Kutta integration.

The measured convergence orders of 1.0129 and 4.0311,
respectively, agree closely with theoretical predictions.

The illustrative stellar model produced a mass of
0.8827 solar masses and a radius of 0.4209 solar radii.

All 19 automated validation tests passed, supporting
the reliability of the computational implementation
within the tested conditions.

PyStar provides an educational framework for exploring
stellar physics, numerical differential equations,
and scientific software development.

## References

1. Gezerlis, A. (2023). Numerical Methods in Physics
   with Python (2nd ed.). Cambridge University Press.

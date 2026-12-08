# PyStar

A Python computational physics tool for modeling
polytropic stellar structure using the Lane–Emden equation.

## Features

- Euler and fourth-order Runge–Kutta solvers
- Stellar surface detection
- Density, pressure, mass, and radius calculations
- Stellar profile visualizations
- Numerical convergence analysis
- 19 automated validation tests

## Installation

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install PyStar:

```bash
python -m pip install .
```

## Quick Start

```bash
python examples/stellar_model.py
```

## Testing

```bash
python -m unittest discover -s tests
```

## Dependencies

- NumPy
- Matplotlib
- SciPy

## Documentation

- [Stellar Theory](docs/theory.md)
- [Numerical Methods](docs/numerical_methods.md)
- [User Guide](docs/user_guide.md)

## Project Status

Version 1.0.0 — Completed and scientifically validated within the tested conditions.

## Reference

Gezerlis, A. (2023). Numerical Methods in Physics
with Python (2nd ed.). Cambridge University Press.

## License

MIT License

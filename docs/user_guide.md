# PyStar User Guide

## Installation

Clone the PyStar repository and navigate into it.

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install PyStar:

```bash
python -m pip install .
```

## Running Examples

### Basic Lane–Emden Model

```bash
python examples/basic_model.py
```

### Physical Stellar Model

```bash
python examples/stellar_model.py
```

### Comparing Polytropic Models

```bash
python examples/compare_polytropes.py
```

### Numerical Convergence Analysis

```bash
python examples/convergence_analysis.py
```

## Running Tests

```bash
python -m unittest discover -s tests
```

## Model Parameters

- n: Polytropic index.
- h: Numerical step size.
- xi_max: Maximum dimensionless radius.
- rho_c: Central density.
- K: Polytropic constant.
- method: Euler or RK4 numerical solver.

## Output

Generated plots are saved in the figures/ directory.
Physical quantities are calculated in SI units.

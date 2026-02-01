# EE 541 - Homework 2

## Directory Structure

```
.
├── README.md
├── raman.txt           # Raman spectroscopy data file
├── q1/                 # Problem 1: Peak Finding
│   └── hw2_q1.ipynb
├── q2/                 # Problem 2: Gibbs Sampler
│   └── hw2_q2.ipynb
└── q3/                 # Problem 3: Root Finding
    ├── hw2p3.py
    └── func.py         # Example function (for testing)
```

## Problem 1: Peak Finding

Analyzes Raman spectroscopy data to identify spectral peaks.

**Files:**
- `q1/hw2_q1.ipynb` - Jupyter notebook with analysis

**Approach:**
1. Load wavenumber/intensity data from raman.txt
2. Use scipy's find_peaks for initial peak detection
3. Refine peak locations using spline interpolation
4. Find precise peaks via zero-crossings of the derivative

**Output:**
- Top 8 peak wavenumbers (sorted by intensity)
- Full spectrum figure with peak markers
- Zoomed figures for top 4 peaks

## Problem 2: Gibbs Sampler

Implements Gibbs sampling for the 2D Ising model.

**Files:**
- `q2/hw2_q2.ipynb` - Jupyter notebook with simulation

**Approach:**
- 20x20 grid with binary spins {-1, +1}
- Energy: E(s) = -sum over neighbors of s_i * s_j
- Flip probability: P(flip) = 1 / (1 + exp(beta * delta_E))
- Run for beta = {0.2, 0.4, 0.6}

**Output:**
- Energy vs iteration plot
- Magnetization vs iteration plot
- Grid state visualizations at iterations {0, 100, 500, 1000}

## Problem 3: Root Finding

Secant method implementation for finding function roots.

**Files:**
- `q3/hw2p3.py` - Main script

**Usage:**
```bash
python hw2p3.py "a" "b"
```

**Requirements:**
- a and b must be numeric
- a < b
- f(a) * f(b) < 0 (Bolzano's theorem)

**Output:**
- N (number of iterations)
- x_{N-2}, x_{N-1}, x_N (last three approximations)

## Dependencies

- Python 3.x
- NumPy
- SciPy
- Matplotlib

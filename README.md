# Numerical Methods Toolkit

Three self-contained numerical experiments built around classic algorithms in
scientific computing:

- **Spectral peak detection** — locating Raman peaks with `scipy.find_peaks`
  followed by spline-based subpixel refinement.
- **Gibbs sampling on the 2D Ising model** — Markov-chain Monte Carlo on a
  20×20 spin grid swept over inverse temperatures and observed approaching
  equilibrium magnetization.
- **Secant root-finding** — a from-scratch (standard library + matplotlib)
  CLI implementation of the secant method with Bolzano-condition validation.

## Layout

```
raman_peak_finding/      # Notebook + figures for spectral analysis
ising_gibbs_sampler/     # Notebook + figures for Ising MCMC
secant_root_finder/      # Standalone CLI tool (Python only)
data/raman.txt           # Raman spectroscopy sample (wavenumber, intensity)
```

## Spectral peak detection

`raman_peak_finding/peak_finding.ipynb` analyzes a Raman spectrum stored in
`data/raman.txt` (two columns: wavenumber, intensity). The pipeline:

1. Initial peak candidates from `scipy.signal.find_peaks` with a prominence
   threshold.
2. Cubic-spline interpolation around each candidate.
3. Subpixel refinement via zero-crossings of the spline derivative.

Output: top-8 peaks ranked by intensity, full spectrum overlay, and zoomed
panels for the four largest peaks.

## Gibbs sampling on the Ising model

`ising_gibbs_sampler/ising_sampler.ipynb` runs single-site Gibbs updates on a
20×20 lattice with periodic boundaries. Spins are flipped with probability
`1 / (1 + exp(β·ΔE))`. The notebook sweeps β ∈ {0.2, 0.4, 0.6} for 1000
sweeps each and tracks energy, magnetization, and lattice snapshots at
iterations {0, 100, 500, 1000}. Larger β collapses the lattice into ordered
domains, illustrating the ferromagnetic phase transition.

## Secant root-finder CLI

```bash
python secant_root_finder/secant.py <a> <b>
```

Pure-Python implementation (no NumPy/SciPy). `func.py` defines the target
function — replace it to find roots of any continuous `f(x)`. Inputs are
validated for numeric type, ordering (`a < b`), and the Bolzano condition
(`f(a)·f(b) < 0`). The script reports the number of iterations to converge
and the last three iterates.

## Dependencies

- Python 3.10+
- NumPy, SciPy, Matplotlib (notebooks)
- Standard library only (`secant_root_finder/`)

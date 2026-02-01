#!/usr/bin/env python3
"""
Homework 2 - Problem 3: Secant Method Root Finding

This script uses the secant method to find the root of a function f(x)
in the interval [a, b].

Usage: python hw2p3.py "a" "b"

Requirements:
- Only Python standard library and matplotlib (no numpy/scipy)
- Command line arguments for interval endpoints
- Validates inputs and checks Bolzano's theorem condition
- Outputs N (iterations) and last three approximations
"""

import sys
from func import f


def secant_method(f, x0, x1, tol=1e-10, max_iter=1000):
    """
    Secant method for root finding.

    Uses the recurrence:
    x_n = x_{n-1} - f(x_{n-1}) * (x_{n-1} - x_{n-2}) / (f(x_{n-1}) - f(x_{n-2}))

    Parameters:
    - f: function to find root of
    - x0, x1: initial guesses (interval endpoints)
    - tol: convergence tolerance |x_{k+1} - x_k| < tol
    - max_iter: maximum iterations

    Returns:
    - N: number of iterations to converge
    - x_N_2, x_N_1, x_N: last three approximations
    """
    x_prev = x0
    x_curr = x1

    history = [x0, x1]

    for n in range(2, max_iter + 2):
        f_prev = f(x_prev)
        f_curr = f(x_curr)

        # check for division by zero
        if abs(f_curr - f_prev) < 1e-15:
            break

        # secant method formula
        x_next = x_curr - f_curr * (x_curr - x_prev) / (f_curr - f_prev)
        history.append(x_next)

        # check convergence
        if abs(x_next - x_curr) < tol:
            N = n
            return N, history[-3], history[-2], history[-1]

        x_prev = x_curr
        x_curr = x_next

    # max iterations reached
    N = len(history) - 1
    return N, history[-3], history[-2], history[-1]


def main():
    # check number of arguments
    if len(sys.argv) != 3:
        print("Range error", file=sys.stderr)
        sys.exit(1)

    # parse and validate a and b
    try:
        a = float(sys.argv[1])
    except ValueError:
        print("Range error", file=sys.stderr)
        sys.exit(1)

    try:
        b = float(sys.argv[2])
    except ValueError:
        print("Range error", file=sys.stderr)
        sys.exit(1)

    # check a < b
    if a >= b:
        print("Range error", file=sys.stderr)
        sys.exit(1)

    # check Bolzano's theorem: f(a) * f(b) < 0
    fa = f(a)
    fb = f(b)

    if fa * fb >= 0:
        print("Range error", file=sys.stderr)
        sys.exit(1)

    # run secant method
    N, x_N_2, x_N_1, x_N = secant_method(f, a, b)

    # output results
    print(N)
    print(f"{x_N_2:.15g}")
    print(f"{x_N_1:.15g}")
    print(f"{x_N:.15g}")


if __name__ == "__main__":
    main()

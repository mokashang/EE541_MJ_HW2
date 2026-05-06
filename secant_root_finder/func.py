"""Target function for the secant root finder.

Replace ``f`` with the function whose root you want to find. The example
below uses cos(x), which has roots at the odd multiples of pi/2.
"""

import math


def f(x):
    return math.cos(x)

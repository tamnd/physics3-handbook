"""F2, Chapter 4, fig:dis-uniform-sums. Sums of rectangular errors, from their exact densities.

(a) The rectangular density of half-width a, height 1/(2a), with the band within one standard deviation a/sqrt(3)
shaded: it holds 1/sqrt(3) = 0.577 of the area. (b) The densities of the sum of n = 1, 2, 3 independent rectangular
errors of half-width a, against y/a: the rectangle, the triangle of half-width 2a, and the three parabolic pieces of
half-width 3a (the Irwin-Hall density), with the Gaussian of the same variance n a^2/3 = a^2 dashed beside n = 3.
The asserts check the areas, the variances and the band.
"""

import math

import numpy as np

from _f2_04 import gauss

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def irwin_hall(w, n):
    """The density of the sum of n independent uniform variables on (0, 1)."""
    if w <= 0 or w >= n:
        return 0.0
    return sum((-1) ** j * math.comb(n, j) * (w - j) ** (n - 1) for j in range(int(math.floor(w)) + 1)) / \
        math.factorial(n - 1)


def dens(y, n):
    """The density, in units of 1/a, of the sum of n rectangular errors of half-width 1 at y (units of a)."""
    return irwin_hall((y + n) / 2, n) / 2


BAND = 1 / math.sqrt(3)
assert round(2 * BAND * 0.5, 3) == 0.577
_y = np.linspace(-3, 3, 60001)
_dy = _y[1] - _y[0]
for _n in (1, 2, 3):
    _f = np.array([dens(v, _n) for v in _y])
    assert abs(_f.sum() * _dy - 1) < 1e-3 and abs((_y ** 2 * _f).sum() * _dy - _n / 3) < 1e-3
assert abs(dens(0, 2) - 0.5) < 1e-12 and abs(dens(0, 3) - 0.375) < 1e-12

ALT = ("Two panels of densities against the error in units of a. (a) A flat rectangle of height one half from -1 to "
       "1, with the band from -0.577 to 0.577 shaded and labelled 0.577. (b) Three curves: the same flat rectangle, "
       "a triangle from -2 to 2 with its peak of one half at 0, and a rounded hump from -3 to 3 with its peak of "
       "0.375 at 0. A dashed bell curve lies close to the rounded hump.")


@figure("f2-04-uniform-sums", size=(FULL, 2.1), panels=2, share=False, ratios=(0.8, 1.2), alt=ALT)
def uniform_sums(a, b):
    f = ph.Frame(a, (-1.6, 1.6), (0, 0.65), box=(0, 0, 1.9, 1.8))
    f.axes("y/a", "", "", "", xticks=(-1, 0, 1), yticks=(0, 0.5), yticklabels=("0", "1/(2a)"), grid=False, over=0.1)
    a.region([f(-BAND, 0), f(-BAND, 0.5), f(BAND, 0.5), f(BAND, 0)], color="series1", k=0.6)
    a.path([f(-1.5, 0), f(-1, 0), f(-1, 0.5), f(1, 0.5), f(1, 0), f(1.5, 0)], color="series1", width=style.CURVE)
    a.label(f(0, 0.25), "0.577", pos="center")
    a.caption = "one rounding"
    g = ph.Frame(b, (-3.4, 3.4), (0, 0.65), box=(0, 0, 2.9, 1.8))
    g.axes("y/a", "", "", "", xticks=(-3, -2, -1, 0, 1, 2, 3), yticks=(0, 0.5), yticklabels=("0", "1/(2a)"),
           grid=False, over=0.1)
    b.path([g(-3.3, 0), g(-1, 0), g(-1, 0.5), g(1, 0.5), g(1, 0), g(3.3, 0)], color="series1", width=style.CURVE)
    b.path([g(-2, 0), g(0, 0.5), g(2, 0)], color="series2", width=style.CURVE)
    g.curve(lambda y: dens(y, 3), -3, 3, color="series3", width=style.CURVE)
    g.curve(lambda y: gauss(y, 0, 1), -3.3, 3.3, color="ink", width=style.CTRL, dash="dashed")
    b.label(g(0.6, 0.5), "n = 1", pos="above right", gap=1)
    b.label(g(1.25, 0.19), "n = 2", pos="right", gap=3)
    b.label(g(-1.6, 0.2), "n = 3", pos="left", gap=4)
    b.caption = "sums of roundings"

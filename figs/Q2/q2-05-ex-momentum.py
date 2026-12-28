"""Q2, Chapter 5, exr:brk-two-places. The momentum of an electron on two pieces of 0.2 nm whose middles are 1 nm apart.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import near  # noqa: E402

PLANCK, D, W = 6.62607015e-34, 1.0e-9, 0.2e-9
assert near(5 * PLANCK / D / 1e-24, 3.3, 1) and near(PLANCK / W / 1e-24, 3.3, 1)


def density(p):
    """Relative to the value at p = 0, for p in 1e-24 kg m/s."""
    x, y = math.pi * p * 1e-24 * D / PLANCK, math.pi * p * 1e-24 * W / PLANCK
    return math.cos(x) ** 2 * (1 if abs(y) < 1e-9 else (math.sin(y) / y) ** 2)


ALT = ("Narrow stripes under a broad hump, against the momentum from minus 5 to 5 in units of ten to the minus 24 "
       "kilogram metres per second. The highest stripe is at 0. The next ones are 0.66 apart and get lower. At 3.3 the "
       "hump ends, and there is no stripe. Beyond it come low stripes again.")


@figure("q2-05-ex-momentum", size=(FULL, 2.2), alt=ALT)
def ex_momentum(c):
    g = ph.Frame(c, (-5, 5), (0, 1.08), box=(0, 0, 10.0, 3.1))
    for i in range(-50, 51, 2):
        c.segment(g(i / 10, 0), g(i / 10, 1.05), color="light", width=style.GRID)
    g.axes("p", r"|\Phi|^2", r"10^{-24}\,kg\,m/s", "", xticks=range(-5, 6), yticks=[], over=(0.12, 0.1))
    g.curve(density, n=900, color="accent")

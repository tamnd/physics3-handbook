"""Q2, Chapter 3, fig:tnl-filter. The distribution of the energy in a packet of 1.0 nm and 1.0 eV, and in the part of
it behind a barrier of 2.0 eV and 1.0 nm. Both have the area 1.
"""

import math
import os
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03b import EPS, ONE, through  # noqa: E402

S = 1.0                                                              # sigma_x in nm, so sigma_k = 1/(2 S)


def w_in(e):
    k = math.sqrt(e / EPS)
    return math.exp(-2 * S * S * (k - ONE) ** 2) * S * math.sqrt(2 / math.pi) / (2 * EPS * k)


def t_of(e):
    return abs(through(math.sqrt(e / EPS), 2.0, 1.0)[1]) ** 2


H = 0.002
GRID = [H * (i + 0.5) for i in range(2500)]
T = sum(w_in(e) * t_of(e) for e in GRID) * H
assert f"{sum(map(w_in, GRID)) * H:.2f} {T:.1e}" == "1.00 2.8e-04"
assert f"{sum(e * w_in(e) * t_of(e) for e in GRID) * H / T:.3f}" == "1.265"
ALT = ("Two curves against the energy from 0 to 2.5 electronvolts. The dashed one, the incoming packet, is a hill "
       "with its top of 2.1 near 1.0. The solid one, the packet behind the barrier, is lower. Its top of 1.7 lies "
       "near 1.2, and it reaches farther to the right.")


@figure("q2-03-filter", size=(WIDE, 2.4), alt=ALT)
def energies(c):
    g = ph.Frame(c, (0, 2.5), (0, 2.4), box=(0, 0, 8.0, 3.7))
    g.axes("E", "w", "eV", r"eV^{-1}", xticks=[0, 0.5, 1, 1.5, 2, 2.5], yticks=[0, 0.5, 1, 1.5, 2], over=(0.12, 0.12))
    g.curve(lambda e: w_in(max(e, 1e-3)), n=300, color="ink", dash="dashed")
    g.curve(lambda e: w_in(max(e, 1e-3)) * t_of(max(e, 1e-3)) / T, n=300, color="accent")

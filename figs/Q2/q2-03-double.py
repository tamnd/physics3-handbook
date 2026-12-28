"""Q2, Chapter 3, fig:tnl-double. T against the energy for an electron of the mass 0.067 m_e at two barriers of 0.30 eV,
each 3.0 nm wide, with a gap of 5.0 nm (solid), and at one of the two barriers (dashed). See ex:tnl-double.
"""

import math
import os
import sys

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03 import Walls  # noqa: E402

M, PAIR = 0.067, [(0.3, 3.0), (0.0, 5.0), (0.3, 3.0)]
PEAK = 0.0885987
assert f"{Walls(PEAK, PAIR, mass=M).t:.3f} {Walls(PEAK, PAIR[:1], mass=M).t:.3f}" == "1.000 0.083"
assert f"{Walls(0.05, PAIR, mass=M).t:.2g} {Walls(0.05, PAIR[:1], mass=M).t:.2g}" == "0.00087 0.041"
assert Walls(PEAK - 0.00236, PAIR, mass=M).t > 0.45 < Walls(PEAK + 0.00236, PAIR, mass=M).t
ALT = ("T on a logarithmic scale from 0.0001 to 1 against the energy from 0 to 0.2 electronvolts. The dashed "
       "curve, for one barrier, rises slowly from 0.01 to 0.2. The solid curve, for two barriers, lies far below "
       "it at most energies. Near 0.089 it shoots up in a narrow peak that reaches 1, and it falls back below the "
       "dashed curve on the other side.")


@figure("q2-03-double", size=(WIDE, 2.6), alt=ALT)
def double(c):
    g = ph.Frame(c, (0, 0.2), (-4, 0), box=(0, 0, 8.0, 4.1))
    g.axes("E", "T", "eV", "", xticks=[0, 0.05, 0.1, 0.15, 0.2], yticks=[-4, -3, -2, -1, 0],
           yticklabels=["0.0001", "0.001", "0.01", "0.1", "1"], over=(0.12, 0.15))
    xs = sorted([0.02 + 0.18 * i / 300 for i in range(301)] + [PEAK + 0.006 * i / 60 for i in range(-60, 61)])
    xs = [0.001 + 0.019 * i / 40 for i in range(40)] + xs
    for pieces, col, dash in ((PAIR[:1], "ink", "dashed"), (PAIR, "accent", None)):
        pts = [(e, math.log10(t)) for e, t in ((e, Walls(e, pieces, mass=M).t) for e in xs) if t >= 1e-4]
        g.curve(([p[0] for p in pts], [p[1] for p in pts]), color=col, **({"dash": dash} if dash else {}))

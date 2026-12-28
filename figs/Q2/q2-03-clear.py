"""Q2, Chapter 3, fig:tnl-clear. (a) T against the energy for barriers of 2.0 eV, 0.50 nm (solid) and 1.0 nm (dashed)
wide. T = 1 at 3.504 and 8.016 eV for the first one, eq:tnl-clear. (b) T for a well of 10 eV and 0.50 nm.
"""

import math
import os
import sys

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03 import EPS, Walls  # noqa: E402

CLEAR = [2 + (n * math.pi / 0.5) ** 2 * EPS for n in (1, 2)]
OPEN = [(n * math.pi / 0.5) ** 2 * EPS - 10 for n in (3, 4)]
assert [f"{e:.2f}" for e in CLEAR + OPEN] == ["3.50", "8.02", "3.54", "14.07"]
ALT = ("Two panels with T from 0 to 1. Panel a: T against the energy from 0 to 10 electronvolts. The solid curve is "
       "small below 1, 0.23 at 2, and touches 1 at 3.5 and at 8.0 with a shallow dip to 0.94 between them. The "
       "dashed curve stays near zero up to 1.6, then rises steeply and touches 1 at 2.4, 3.5, 5.4 and 8.0, with a "
       "dip to 0.69 after the first of these. Panel b: T against the energy from 0 to 16 electronvolts. It rises "
       "from zero to 1 at 3.5, dips to 0.85 near 7.4 and touches 1 again at 14.1.")


@figure("q2-03-clear", size=(FULL, 2.4), panels=2, alt=ALT)
def clear(a, b):
    g = ph.Frame(a, (0, 10), (0, 1.08), box=(0, 0, 4.7, 3.6))
    g.axes("E", "T", "eV", "", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 0.2, 0.4, 0.6, 0.8, 1], over=(0.12, 0.05))
    for w, col, dash in ((1.0, "ink", "dashed"), (0.5, "accent", None)):
        g.curve(lambda e, w=w: Walls(max(e, 1e-6), [(2.0, w)]).t, n=601, color=col, **({"dash": dash} if dash else {}))
    for e in CLEAR:
        a.point(g(e, 1), color="accent", r=2.4)
    h = ph.Frame(b, (0, 16), (0, 1.08), box=(0, 0, 4.7, 3.6))
    h.axes("E", "T", "eV", "", xticks=[0, 4, 8, 12, 16], yticks=[0, 0.2, 0.4, 0.6, 0.8, 1], over=(0.12, 0.05))
    h.curve(lambda e: Walls(max(e, 1e-6), [(-10.0, 0.5)]).t, n=601, color="accent")
    for e in OPEN:
        b.point(h(e, 1), color="accent", r=2.4)
    a.caption, b.caption = "two barriers", "a well"

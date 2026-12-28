"""Q2, Chapter 3, fig:tnl-barrier. A barrier of 2.0 eV and 0.30 nm and an electron of 1.0 eV: the potential with the
waves in the three regions, and below it the density, with |A|^2 = 1. T = 0.169 (tbl:tnl-width).
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03 import Walls  # noqa: E402

A = 0.3
W = Walls(1.0, [(2.0, A)])
assert f"{W.t:.3f} {W.density(0):.2f} {W.density(1):.3f}" == "0.169 1.83 0.169"
ALT = ("Two parts with the same x axis from minus 1.2 to 1.2 nanometres. Above, the potential energy is zero except "
       "from 0 to 0.3, where it is 2 electronvolts. A dashed line runs at half of this height. On the left of the "
       "barrier an arrow A points to the right and an arrow B to the left, on the right of it an arrow F points "
       "to the right. Below, the density swings between 0.01 and 3.7 on the left, falls inside the barrier from "
       "1.8 to 0.17, and keeps this value on the right.")


@figure("q2-03-barrier", size=(FULL, 3.6), alt=ALT)
def barrier(c):
    g = ph.Frame(c, (-1.2, 1.2), (0, 4), box=(0, 0, 9.2, 3.0))
    u = ph.Frame(c, (-1.2, 1.2), (0, 2), box=(0, 4.1, 9.2, 5.7))
    for f, top in ((g, 4), (u, 2)):
        c.region([f(0, 0), f(A, 0), f(A, top), f(0, top)], color="muted", k=0.75)
    g.axes("x", r"|\psi|^2", "nm", "", xticks=[-1, -0.5, 0, 0.3, 1], yticks=[0, 1, 2, 3, 4], over=(0.1, 0.1))
    g.curve(W.density, n=800, color="accent")
    c.path([u(-1.2, 0), u(0, 0), u(0, 2), u(A, 2), u(A, 0), u(1.2, 0)], color="ink", width=style.CURVE)
    c.segment(u(-1.2, 1), u(1.2, 1), color="muted", width=style.CTRL, dash="dashed")
    c.label(u(-1.2, 1), "E", pos="left", gap=4)
    c.label(u(A / 2, 2), "U_0", pos="above", gap=4)
    for x0, x1, y, name in ((-0.95, -0.55, 1.55, "A"), (-0.55, -0.95, 0.5, "B"), (0.6, 1.0, 1.55, "F")):
        c.arrow(u(x0, y), u(x1, y), color="accent", width=style.CURVE)
        c.label(u(max(x0, x1), y), name, pos="right", gap=6)

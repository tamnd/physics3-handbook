"""E1, Chapter 8, fig:bsv-wire-compass. The numbers of ex:bsv-wire-compass: a wire 5.0 cm above a compass carries
10 A toward the north. (a) Side view, with north to the right: the wire above the compass and the
current arrow. (b) Top view: the horizontal field of the Earth, 20 uT north, the field of the wire under it, 40 uT
west, and their sum, along which the needle lies, arctan(40/20) = 63 degrees west of north (assert)."""

import math

import numpy as np
from _e1_08 import MU0, current_arrow

from phb.figlib import FULL, figure, style

BW = MU0 * 10 / (2 * math.pi * 0.05)
assert abs(BW - 4.0e-5) < 1e-7
ANG = math.degrees(math.atan2(40, 20))
assert round(ANG) == 63
S = 0.035  # drawing units for each uT

ALT = ("(a) A side view: a horizontal wire with an arrow toward the north, 5 centimetres above a flat compass on a "
       "table. (b) A top view with north up: an arrow north for the field of the Earth, 20 microtesla, an arrow west "
       "for the field of the wire, 40 microtesla, twice as long, and their sum pointing up and to the left. The "
       "compass needle lies along the sum, 63 degrees west of north.")


@figure("e1-08-wire-compass", size=(FULL, 2.3), panels=2, ratios=(1.2, 1.0), share=False, alt=ALT)
def compass(a, b):
    current_arrow(a, (-1.8, 1.0), (1.8, 1.0), label=r"I = 10\ \mathrm{A}", pos="above", at=0.6, width=style.CURVE)
    a.text((1.8, 1.0), "N", pos="right", gap=4)
    a.text((-1.8, 1.0), "S", pos="left", gap=4)
    a.path([(-0.55, -0.12), (0.55, -0.12), (0.55, 0.0), (-0.55, 0.0)], color="ink", width=style.VECTOR, closed=True,
           fill="white")
    a.segment((-1.8, -0.12), (1.8, -0.12), color="muted", width=style.CTRL)
    a.text((0, -0.12), "compass", pos="below", size="small", gap=3)
    a.arrow((0.9, 0.0), (0.9, 1.0), color="muted", width=style.CTRL, both=True)
    a.label((0.9, 0.5), r"5.0\ \mathrm{cm}", pos="right", gap=3)
    a.caption = "from the side"

    o = np.array([0.0, 0.0])
    be = np.array([0.0, 20 * S])
    bw = np.array([-40 * S, 0.0])
    b.circle(o, 0.95, color="muted", width=style.CTRL)
    b.arrow(o, be, color="ink", width=style.VECTOR, label=r"\mathbf{B}_E", pos="right")
    b.arrow(o, bw, color="ink", width=style.VECTOR, label=r"\mathbf{B}_w", pos="below")
    b.helper(be, be + bw)
    b.helper(bw, be + bw)
    b.arrow(o, be + bw, color="accent", width=style.CURVE)
    n = (be + bw) / np.linalg.norm(be + bw)
    b.path([-0.85 * n, 0.85 * n], color="accent", width=2.2)
    b.angle(o, (0, 1), be + bw, r"63^\circ", r=22)
    b.text((0, 0.95), "N", pos="above", gap=3)
    b.text((-0.95, 0), "W", pos="left", gap=3)
    b.caption = "from above"

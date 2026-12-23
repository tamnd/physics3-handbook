"""S15, Chapter 1, fig:fan-exr-ring (exr:fan-ring). A light ring on a smooth floor seen from above, with the axis x to
the east and y to the north. Rope A pulls with 300 N at 0 degrees, rope B with 400 N at 100 degrees (RG_* of
_s15_01c.py); each pull is a solid arrow along its rope, to one scale, and the 100 degree arc runs from the axis x to
rope B. The ropes run on to small posts. Rope C is left for the reader (456 N at 239.7 degrees).
"""

import numpy as np

from _s15_01c import RG_A, RG_B, RG_TB, cosd, sind

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (RG_A, RG_B, RG_TB) == (300.0, 400.0, 100.0)

ALT = ("A view from above. A small ring sits at the centre, with a short axis x pointing right, marked east, and a short "
       "axis y pointing up, marked north. Rope A runs from the ring to the right, to a post, and a solid arrow along "
       "it is marked 300 N. Rope B runs from the ring up and a little to the left, to a post, and a longer solid arrow "
       "along it is marked 400 N. An arc from the axis x to rope B is marked 100 degrees.")

K = 0.004                      # units of the drawing for each newton
L = 2.1                        # the length of each rope to its post
R = 0.07                       # the radius of the ring


def unit(t):
    return np.array([cosd(t), sind(t)])


@figure("s15-01-exr-ring", size=(3.6, 2.6), alt=ALT)
def ring(c):
    O = np.array([0.0, 0.0])
    for t, F, name in ((0.0, RG_A, "A"), (RG_TB, RG_B, "B")):
        e = unit(t)
        post = L * e
        ph.rope(c, [tuple(O + R * e), tuple(post)])
        c.circle(tuple(post), 0.06, color="ink", width=style.CTRL, fill="muted!50")
        c.text(tuple(post), f"rope {name}", pos="right" if t == 0.0 else "left", gap=5)
        tip = ph.force(c, O + R * e, K * F * e, kind="tension")
        c.label(tuple(tip), rf"{F:.0f}\,\mathrm{{N}}", pos="below" if t == 0.0 else "right", gap=4,
                color="series4")
    c.circle(tuple(O), R, color="ink", width=style.VECTOR, fill="white")
    c.angle(tuple(O), (1.0, 0.0), tuple(unit(RG_TB)), r"100^\circ", r=20)
    ph.coord_axes(c, origin=(-1.7, -1.05), length=0.55, labels=("x", "y"))
    c.text((-1.15, -1.05), "east", pos="below", gap=4)
    c.text((-1.7, -0.5), "north", pos="left", gap=8)
    c.view(-2.2, 2.9, -1.4, 2.25)

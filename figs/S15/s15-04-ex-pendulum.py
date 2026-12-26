"""S15, Chapter 4, fig:cen-ex-pendulum (ex:cen-pendulum). A pendulum of length L (2 units of the drawing) hung from a
hatched ceiling, the bob at the release, 30 degrees (PE_TH of _s15_04a.py) to the left of the vertical, and at its
lowest point, drawn dashed, with the open arrow of its velocity v_2 there. The angle theta is marked at the support.
Thin dashed level lines through the bob at the release and through the lowest point; on the left two double arrows
mark L cos(theta) from the ceiling down to the release and h from the release down to the lowest point.
"""

import math

import numpy as np

from _s15_03a import open_arrow
from _s15_04a import PE_TH, pendulum_bob

from phb.figlib import figure, style
from phb.figlib import physics as ph

L = 2.0
P = np.array([0.0, 0.0])
XD = -1.45        # the double arrows stand here

ALT = ("A pendulum hangs from a hatched ceiling. A solid bob on a solid string marked L is drawn up to the left, at "
       "an angle marked theta from a dashed vertical line. A grey bob on the dashed vertical line hangs at the lowest "
       "point, with an open arrow pointing to the right, marked v 2. Thin dashed level lines run to the left from "
       "the upper bob and from the lowest point. On the left, a double arrow from the ceiling down to the level of "
       "the upper bob is marked L cos theta, and a short double arrow from there down to the lowest point is marked "
       "h.")


@figure("s15-04-ex-pendulum", size=(3.0, 2.5), alt=ALT)
def ex_pendulum(c):
    ph.ceiling(c, XD - 0.15, 0.5, 0.0)
    low = pendulum_bob(c, P, L, 0.0, r=0.1, dashed=True)
    bob = pendulum_bob(c, P, L, -PE_TH, r=0.1)
    c.angle(tuple(P), tuple(bob), tuple(low), None, r=26)
    mid = 0.62 * np.array([math.sin(math.radians(-PE_TH / 2)), -math.cos(math.radians(PE_TH / 2))])
    c.label(tuple(mid), r"\theta", pos="center")
    c.label(tuple(bob / 2), r"L", pos="left", gap=4)
    c.path([tuple(bob - (0.12, 0.0)), (XD - 0.1, bob[1])], color="muted", width=style.CONSTR, dash="dashed")
    c.path([tuple(low - (0.12, 0.0)), (XD - 0.1, low[1])], color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(c, (XD, 0.0), (XD, bob[1]), r"L\cos\theta", offset=0.0)
    ph.dimension(c, (XD, bob[1]), (XD, low[1]), r"h", offset=0.0)
    open_arrow(c, low + (0.16, 0.0), low + (0.7, 0.0), w=0.035, head=0.13)
    c.label(tuple(low + (0.7, 0.0)), r"v_2", pos="right", gap=3)

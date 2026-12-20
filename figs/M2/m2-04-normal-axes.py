"""M2, Chapter 4, fig:cpl-normal-axes. The plane of x1 and x2, and the turned axes of the normal coordinates along
the diagonals: q1 = x1 + x2 along (1, 1) and q2 = x1 - x2 along (1, -1). The point P = (1.8, 0.8) projects on the
turned axes at (x1 + x2)/sqrt2 = q1/sqrt2 and (x1 - x2)/sqrt2 = q2/sqrt2 (eq:cpl-normal-coordinates)."""

import math

from phb.figlib import WIDE, figure

ALT = ("Two perpendicular axes x 1 and x 2. Two more axes, q 1 and q 2, run along the diagonals: q 1 up and to the "
       "right, and q 2 down and to the right. A point P in the first quadrant has dashed lines to both pairs of "
       "axes. Its feet on the x axes are marked x 1 and x 2, and its feet on the diagonal axes are marked q 1 over "
       "root 2 and q 2 over root 2.")


@figure("m2-04-normal-axes", size=(WIDE, 3.0), alt=ALT)
def normal_axes(c):
    c.view(-4.25, 4.25, -3.0, 3.0)
    R = 2.7
    c.arrow((-R, 0), (R + 0.3, 0), color="ink", width=0.6)
    c.arrow((0, -R), (0, R + 0.1), color="ink", width=0.6)
    c.label((R + 0.3, 0), "x_1", pos="right")
    c.label((0, R + 0.1), "x_2", pos="right")
    s = R / math.sqrt(2)
    c.arrow((-s, -s), (s + 0.2, s + 0.2), color="accent", width=0.9)
    c.arrow((-s, s), (s + 0.2, -s - 0.2), color="accent", width=0.9)
    c.label((s + 0.2, s + 0.2), "q_1", pos="right", color="accent")
    c.label((s + 0.2, -s - 0.2), "q_2", pos="right", color="accent")
    x1, x2 = 1.8, 0.8
    c.point((x1, x2), "P", pos="above right", r=2.2)
    c.path([(x1, x2), (x1, 0)], color="muted", width=0.4, dash="dashed")
    c.path([(x1, x2), (0, x2)], color="muted", width=0.4, dash="dashed")
    c.label((x1, 0), "x_1", pos="below")
    c.label((0, x2), "x_2", pos="left")
    a = (x1 + x2) / 2
    b = (x1 - x2) / 2
    c.path([(x1, x2), (a, a)], color="muted", width=0.4, dash="dashed")
    c.path([(x1, x2), (b, -b)], color="muted", width=0.4, dash="dashed")
    c.point((a, a), r=1.6, color="accent")
    c.point((b, -b), r=1.6, color="accent")
    c.label((a, a), r"q_1/\sqrt2", pos="above left", color="accent")
    c.label((b, -b), r"q_2/\sqrt2", pos="below left", color="accent")

"""S15, Chapter 1, fig:fan-ex-kick (ex:fan-kick). The kick at 20 m/s and 30 degrees from level ground, no air, drawn
to scale (one metre the same across and up): the path, the launch velocity v_0 = 20 m/s with its 30 degree arc, a
dashed line from the ground up to the top of the path at half the time of flight, H = 5.10 m, the velocity at the
top, horizontal, v_0x = 17.3 m/s, and the landing point at R = 35.3 m, t = 2.04 s (KICK of _s15_01b.py).
"""

import numpy as np

from _s15_01b import KICK, KICK_T, KICK_V0, path, unit

from phb.figlib import figure, style
from phb.figlib import physics as ph

VX, VY, TF, H, R = KICK
assert (f"{VX:.1f}", f"{TF:.2f}", f"{H:.2f}", f"{R:.1f}") == ("17.3", "2.04", "5.10", "35.3")
S = 0.25                       # metres of drawing for each m/s of an arrow

ALT = ("A graph to scale of height y in metres, from 0 to 10, against distance x in metres, from 0 to 40. A curve "
       "leaves the origin, rises to a top at x of about 18 m and comes down at x of about 35 m. At the origin an "
       "arrow marked v 0 equals 20 m/s points along the curve, at an angle marked 30 degrees. A dashed line rises "
       "from the ground to the top, marked H equals 5.10 m. At the top a horizontal arrow points to the right, "
       "marked v 0 x equals 17.3 m/s. A dot at the landing point is marked R equals 35.3 m, t equals 2.04 s.")


@figure("s15-01-ex-kick", size=(5.1, 1.55), alt=ALT)
def ex_kick(c):
    f = ph.Frame(c, (0, 40), (0, 10))
    f.axes("x", "y", "m", "m", xticks=[0, 10, 20, 30, 40], yticks=[0, 5, 10], over=(1.5, 1.2))
    f.curve((path(KICK_V0, KICK_T)[:, 0], path(KICK_V0, KICK_T)[:, 1]), color="accent")
    v = S * KICK_V0 * unit(KICK_T)
    c.arrow((0.0, 0.0), tuple(v), color="ink", width=style.VECTOR)
    c.label(tuple(v), r"v_0 = 20\,\mathrm{m/s}", pos="below right", gap=3)
    c.angle((0.0, 0.0), (8.0, 0.0), tuple(v), r"30^\circ", r=20)
    top = np.array([R / 2, H])
    c.path([(R / 2, 0.0), tuple(top)], color="ink", width=style.CONSTR, dash="dashed")
    c.label((R / 2, H * 0.45), r"H = 5.10\,\mathrm{m}", pos="right", gap=3)
    c.arrow(tuple(top), tuple(top + (S * VX, 0.0)), color="ink", width=style.VECTOR)
    c.label(tuple(top + (S * VX, 0.0)), r"v_{0x} = 17.3\,\mathrm{m/s}", pos="above right", gap=2)
    c.point((R, 0.0), r"R = 35.3\,\mathrm{m},\ t = 2.04\,\mathrm{s}", pos="above right", r=2.2)

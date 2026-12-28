"""Q1, Chapter 13, fig:sch-box-levels. The first four states of a particle in a box, eq:sch-box-psi and
eq:sch-box-energy. Each wave sin(n pi x/L) is drawn on the line of its energy n^2 E_1 with the height 1.2 in units of
E_1, so that neighbouring waves do not touch. The program checks that state n has n - 1 nodes inside the box.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A tall box drawn as two thick vertical walls at x equals 0 and x equals L, with the energy axis up. Four "
       "horizontal lines inside the box mark the levels E1, 4 E1, 9 E1 and 16 E1, labelled n equals 1 to 4 on the "
       "right. On each line sits a wave that is zero at both walls: half a sine hump on the lowest, a full sine wave "
       "on the next, one and a half on the third and two full waves on the top one. The waves have 0, 1, 2 and 3 "
       "crossings of their line inside the box.")

S = 1.2
for n in (1, 2, 3, 4):
    xs = [i / 4000 for i in range(1, 4000)]
    nodes = sum(1 for a, b in zip(xs, xs[1:]) if math.sin(n * math.pi * a) * math.sin(n * math.pi * b) < 0)
    assert nodes == n - 1
assert 1 + S < 4 - S


@figure("q1-13-box-levels", size=(WIDE, 2.8), alt=ALT)
def box_levels(c):
    g = ph.Frame(c, (-0.15, 1.15), (0, 18.5), box=(0, 0, 2.6, 2.4))
    for xw in (0, 1):
        c.path([g(xw, 0), g(xw, 18.5)], color="ink", width=2.4)
    c.arrow(g(0, 0), g(1.13, 0), color="ink", width=style.AXIS)
    c.label(g(0, 0), "0", pos="below", size="footnotesize")
    c.label(g(1, 0), "L", pos="below", size="footnotesize")
    c.label(g(1.13, 0), "x", pos="below", size="footnotesize")
    c.arrow(g(-0.12, 0), g(-0.12, 18.5), color="ink", width=style.AXIS)
    c.label(g(-0.12, 18.5), "E", pos="left", size="footnotesize")
    for n, lab in ((1, "E_1"), (2, "4E_1"), (3, "9E_1"), (4, "16E_1")):
        e = n * n
        c.path([g(0, e), g(1, e)], color="muted", width=style.CTRL, dash="dashed")
        g.curve(lambda x, n=n, e=e: e + S * math.sin(n * math.pi * x), 0, 1, color="accent", width=style.CURVE, n=300)
        c.label(g(1, e), f"n = {n}", pos="right", size="footnotesize", gap=4)
        c.label(g(-0.12, e), lab, pos="left", size="footnotesize")
        c.tick(g(-0.12, e), (1, 0))

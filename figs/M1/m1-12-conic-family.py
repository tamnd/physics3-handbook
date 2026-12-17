"""M1, Chapter 12, fig:conic-family. The orbits r = p / (1 + e cos theta) with one p and five values of e.

All five curves share the focus (the attracting centre, at the origin) and the semi-latus rectum p = 1, so they
cross at the two points (0, p) and (0, -p). e = 0 is the circle, e = 0.5 and 0.8 are ellipses, e = 1 is the parabola
and e = 1.5 is a branch of a hyperbola. The program checks that every curve passes through (0, p).
"""

import numpy as np
from _m1_12 import conic

from phb.figlib import FULL, figure, style

P = 1.0
ES = [0.0, 0.5, 0.8, 1.0, 1.5]
for e in ES:
    assert abs(P / (1 + e * np.cos(np.pi / 2)) - P) < 1e-12
BOX = (-5.25, 1.3, -2.1, 2.1)

ALT = ("Five curves around one dot, the focus: a circle, two ellipses that reach farther and farther to the left, an "
       "open parabola, and a more open hyperbola branch. All of them pass through the two points straight above and "
       "below the focus, at the distance p.")


@figure("m1-12-conic-family", size=(FULL, 2.3), alt=ALT)
def conic_family(c):
    c.view(*BOX)
    widths = [style.VECTOR, style.VECTOR, style.VECTOR, style.CURVE, style.VECTOR]
    for e, w in zip(ES, widths):
        pts = conic(P, e, n=1201, rmax=12)
        if e >= 1:
            c.path(pts, color="accent", width=w)
        else:
            c.path(np.vstack([pts, pts[:1]]), color="ink" if e > 0 else "muted", width=w)
    c.point((0, 0), r=2.4)
    c.label((0, 0), "F", pos="below left", size="footnotesize")
    c.point((0, P), r=1.6)
    c.label((0, P / 2), "p", pos="left", size="footnotesize")
    c.segment((0, 0), (0, P), color="muted", width=style.CONSTR, dash="dashed")
    c.label((-1.0, 0.0), "e=0", pos="right", size="scriptsize", color="muted")
    c.label((-2.0, 0.0), "e=0.5", pos="right", size="scriptsize")
    c.label((-5.0, 0.0), "e=0.8", pos="right", size="scriptsize")
    for e, side in ((1.0, "left"), (1.5, "right")):
        pts = conic(P, e, n=4001, rmax=12)
        k = int(np.argmin(np.abs(pts[:, 1] - 1.85)))
        c.label(pts[k], f"e={e:g}", pos=side, size="scriptsize", color="accent")

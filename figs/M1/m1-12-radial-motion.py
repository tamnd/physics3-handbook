"""M1, Chapter 12, fig:radial-motion. A bound orbit moves between two turning points.

(a) The distance r(t) of a body on an orbit with e = 0.5 over two periods: r swings between r_p = a (1 - e) and
r_a = a (1 + e), fast near r_p and slow near r_a. (b) The same orbit in the plane: it stays in the ring between the
circles of radius r_p and r_a, and touches each circle once in each turn. The program computes r(t) from Kepler's
equation and checks the least and the largest value.
"""

import numpy as np
from _m1_12 import ellipse, position

from phb.figlib import FULL, figure, style

A, E = 1.0, 0.5
TS = np.linspace(0, 2, 401)
RS = np.array([np.hypot(*position(A, E, t)) for t in TS])
assert abs(RS.min() - A * (1 - E)) < 1e-9 and abs(RS.max() - A * (1 + E)) < 1e-4

ALT = ("Two panels. Left: a graph of r against t, a wave that stays between two dashed lines r_p and r_a; its dips are "
       "sharp and its tops are broad. Right: an ellipse between two dashed circles centred on the attracting body, "
       "touching the inner circle at one point and the outer circle at the opposite point.")


@figure("m1-12-radial-motion", size=(FULL, 2.3), panels=2, share=False, ratios=(1.3, 1), alt=ALT)
def radial_motion(pa, pb):
    pa.aspect = "auto"
    pa.view(-0.15, 2.35, -0.2, 1.75)
    pa.axes(0, 2.1, 0, 1.6, xlabel="t", ylabel="r", xticks=(1, 2), yticks=(), xticklabels=("T", "2T"), over=0.12)
    for y, name in ((0.5, "r_p"), (1.5, "r_a")):
        pa.segment((0, y), (2.1, y), color="muted", width=style.CONSTR, dash="dashed")
        pa.label((0, y), name, pos="left", size="footnotesize")
    pa.path(np.column_stack([TS, RS]), color="accent", width=style.CURVE)
    pa.caption = "the distance in time"
    th = np.linspace(0, 2 * np.pi, 200)
    for r in (0.5, 1.5):
        pb.path(np.column_stack([r * np.cos(th), r * np.sin(th)]), color="muted", width=style.CONSTR, dash="dashed")
    pb.path(ellipse(A, E), color="accent", width=style.CURVE)
    pb.point((0, 0), r=2.4)
    pb.label((0.5, 0), "r_p", pos="right", size="footnotesize")
    pb.label((-1.5, 0), "r_a", pos="left", size="footnotesize")
    pb.caption = "the orbit in its ring"

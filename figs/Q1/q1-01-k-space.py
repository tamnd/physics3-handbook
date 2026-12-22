"""Q1, Chapter 1, fig:cri-k-space. The modes of a cube as points of a lattice in k-space, the slice k_z = pi/L.

The points are k = (pi/L)(n_x, n_y) with n_x, n_y = 1, 2, ... The quarter circle has the radius K (here 5.3 pi/L)
and the shell reaches K + dK (6.0 pi/L). The program checks that the points are split into inside and outside
without a point on the circle.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

N, K, DK = 7, 5.3, 0.7
PTS = [(i, j) for i in range(1, N + 1) for j in range(1, N + 1)]
assert all(abs(math.hypot(i, j) - K) > 0.05 for i, j in PTS)
INSIDE = sum(1 for i, j in PTS if math.hypot(i, j) < K)

ALT = ("The positive octant of the space of wave vectors, drawn as a square grid of points in the k x, k y plane"
       " with spacing pi over L. A quarter circle of radius K is drawn about the origin. The points inside the "
       "quarter circle are filled and those outside are open. A thin shell between K and K plus d K is shaded.")


def arc_pts(r: float, n: int = 90):
    return [(r * math.cos(math.pi / 2 * k / n), r * math.sin(math.pi / 2 * k / n)) for k in range(n + 1)]


@figure("q1-01-k-space", size=(WIDE, 2.9), alt=ALT)
def k_space(c):
    c.region([(0, 0)] + arc_pts(K + DK) + list(reversed(arc_pts(K))), color="accent", k=0.85)
    c.path([(0, 0), (N + 0.8, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0, 0), (0, N + 0.8)], color="ink", width=style.AXIS, arrow="->")
    c.label((N + 0.8, 0), "k_x", pos="right")
    c.label((0, N + 0.8), "k_y", pos="right")
    c.path(arc_pts(K), color="accent", width=style.CURVE)
    c.path(arc_pts(K + DK), color="accent", width=style.CTRL, dash="dashed")
    for i, j in PTS:
        c.point((i, j), color="ink", r=1.9, hollow=math.hypot(i, j) > K)
    c.arrow((0, 0), (K * math.cos(math.radians(20)), K * math.sin(math.radians(20))), color="ink",
            width=style.CTRL, label="K", pos="below", at=0.6)
    ph.dimension(c, (1, -0.45), (2, -0.45), r"\pi/L")
    c.label(((K + DK / 2) * math.cos(math.radians(52.1)), (K + DK / 2) * math.sin(math.radians(52.1))), r"\mathrm{d}K",
            pos="center", size="footnotesize")

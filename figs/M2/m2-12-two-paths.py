"""M2, Chapter 12, fig:itf-two-paths. Two small sources S1 and S2 a distance d apart send waves to the point P along
the paths r1 and r2. The arc of radius r1 about P cuts r2 at Q, so the part S2 Q of the longer path is the path
difference Delta = r2 - r1 (in the accent). The dashed grey line through the centre O is the perpendicular bisector,
where Delta = 0. Drawn in units of d (d = 1), P at (2.6, 0.95)."""

import math

import numpy as np

from phb.figlib import TEXT_WIDTH, figure, style
from phb.figlib import physics as ph

ALT = ("Two dots S1 and S2 on a vertical line, a distance d apart, and a point P to the upper right. Straight lines "
       "r1 and r2 join each source to P. An arc about P with the radius r1 cuts the longer path r2, and the piece "
       "of r2 left over near S2 is drawn in red and marked Delta, the path difference. A dashed grey line through "
       "the middle of the two sources, at right angles to the line S1 S2, marks the places where Delta is zero.")

D = 1.0
S1, S2 = np.array([0.0, D / 2]), np.array([0.0, -D / 2])
P = np.array([2.6, 0.95])


@figure("m2-12-two-paths", size=(0.62 * TEXT_WIDTH, 1.75), alt=ALT)
def two_paths(c):
    r1, r2 = np.linalg.norm(P - S1), np.linalg.norm(P - S2)
    u2 = (P - S2) / r2
    Q = P - r1 * u2                        # on the path r2, at the distance r1 from P
    assert abs(np.linalg.norm(Q - S2) - (r2 - r1)) < 1e-12
    c.path([(-0.35, 0), (3.1, 0)], color="muted", width=style.CTRL, dash="dashed")
    c.path([S1, P], color="ink", width=style.VECTOR)
    c.path([S2, Q], color="accent", width=2.0)
    c.path([Q, P], color="ink", width=style.VECTOR)
    a0 = math.degrees(math.atan2(*(S2 - P)[::-1]))
    a1 = math.degrees(math.atan2(*(S1 - P)[::-1]))
    c.arc(P, r1, min(a0, a1) - 3, max(a0, a1) + 3, color="muted", width=style.CTRL, dash="dashed")
    c.label(0.5 * (S1 + P), "r_1", pos="above", gap=3)
    c.label(0.5 * (Q + P) + np.array([0.15, 0]), "r_2", pos="below right", gap=3)
    c.label(0.5 * (S2 + Q), "\\Delta", pos="below right", color="accent", gap=3)
    c.point(S1, "S_1", pos="above left", r=2.4)
    c.point(S2, "S_2", pos="below left", r=2.4)
    c.point((0, 0), "O", pos="below left", r=1.4)
    c.point(P, "P", pos="right", r=2.2)
    ph.dimension(c, S2, S1, "d", offset=0.6)

"""M1, Chapter 12, fig:reduced-mass-two-bodies. Two bodies about their centre of mass, and the one-body problem that replaces them.

(a) Bodies 1 and 2 with m1 = 2 m2 move on two similar ellipses (e = 0.5) about the fixed centre of mass C; their
sizes are in the ratio m2 : m1, and the bodies are always on opposite sides of C. Three pairs of simultaneous
positions are joined by thin lines through C. (b) The relative position r = r2 - r1 moves on an ellipse of the same
shape and of the sum of the two sizes, with a focus at a fixed point: the motion of one body of mass mu = m1 m2 / M
pulled by a fixed centre with G M. The program checks that each joining line passes through C.
"""

import numpy as np
from _m1_12 import ellipse, position

from phb.figlib import FULL, figure, style

M1, M2 = 2.0, 1.0
M = M1 + M2
A, E = 1.0, 0.5
F1, F2 = -M2 / M, M1 / M           # r1 = C + F1 r, r2 = C + F2 r
FRACS = [0.0, 0.18, 0.36]
for f in FRACS:
    r = position(A, E, f)
    p1, p2 = F1 * r, F2 * r
    assert abs(p1[0] * p2[1] - p1[1] * p2[0]) < 1e-12        # C, p1 and p2 on one line

ALT = ("Two panels. Left: a small ellipse and a larger ellipse of the same shape that share the point C, on opposite "
       "sides; pairs of dots joined by lines through C show where the two bodies are at the same instant. Right: one "
       "ellipse, the sum of the two, with a fixed dot at its focus and one moving body of mass mu.")


@figure("m1-12-reduced-mass-two-bodies", size=(FULL, 2.3), panels=2, alt=ALT)
def reduced(pa, pb):
    o1 = ellipse(A * abs(F1), E, w=np.pi)
    o2 = ellipse(A * F2, E)
    pa.path(o1, color="ink", width=style.CURVE)
    pa.path(o2, color="accent", width=style.CURVE)
    for k, f in enumerate(FRACS):
        r = position(A, E, f)
        p1, p2 = F1 * r, F2 * r
        pa.segment(p1, p2, color="muted", width=style.CONSTR)
        pa.point(p1, r=3.2)
        pa.point(p2, r=2.2, color="accent")
    r = position(A, E, FRACS[2])
    pa.label(F1 * r, "m_1", pos="below right", gap=4)
    pa.label(F2 * r, "m_2", pos="above", gap=3, color="accent")
    pa.point((0, 0), r=1.8, hollow=True)
    pa.label((0, 0), "C", pos="below left", size="footnotesize")
    pa.caption = "two bodies about $C$"
    o = ellipse(A, E)
    pb.path(o, color="accent", width=style.CURVE)
    pb.point((0, 0), r=2.8)
    pb.label((0, 0), r"GM", pos="below", size="footnotesize")
    r = position(A, E, FRACS[2])
    pb.arrow((0, 0), r, color="ink", label=r"\mathbf{r}", pos="above", at=0.6)
    pb.point(r, r=2.4, color="accent")
    pb.label(r, r"\mu", pos="left", color="accent", gap=4)
    pb.caption = "one body of mass $\\mu$"

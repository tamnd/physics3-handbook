"""E1, Chapter 2, fig:efl-superposition. Superposition: at the point P the field of q1 = +2 (away from q1) and the
field of q2 = -1 (toward q2) add as vectors, by the parallelogram rule. Computed with k = 1."""

import numpy as np

from _e1_02 import charge, field

from phb.figlib import WIDE, figure

ALT = ("A positive charge q1 at the lower left and a negative charge q2 at the lower right. At a point P above them, "
       "an arrow E1 points away from q1 and an arrow E2 points toward q2. Dashed lines complete the parallelogram, "
       "and its diagonal, the total field E, points up and to the right.")

Q1, Q2 = (2.0, (0.0, 0.0)), (-1.0, (4.0, 0.0))
P = np.array([1.6, 2.2])
S = 7.0          # drawing units per unit of field


@figure("e1-02-superposition", size=(WIDE, 2.4), alt=ALT)
def sup(c):
    e1 = S * field([Q1], P)
    e2 = S * field([Q2], P)
    e = e1 + e2
    assert np.allclose(e / S, field([Q1, Q2], P))
    c.view(-0.8, 5.2, -0.7, 4.6)
    c.segment(Q1[1], P, color="muted", width=0.4, dash="dashed")
    c.segment(Q2[1], P, color="muted", width=0.4, dash="dashed")
    charge(c, Q1[1], 2, r=0.22, label="q_1", pos="below")
    charge(c, Q2[1], -1, r=0.22, label="q_2", pos="below")
    c.point(P, label="P", pos="left")
    c.segment(P + e1, P + e, color="muted", width=0.5, dash="dashed")
    c.segment(P + e2, P + e, color="muted", width=0.5, dash="dashed")
    c.arrow(P, P + e1, label=r"\mathbf{E}_1", pos="left")
    c.arrow(P, P + e2, label=r"\mathbf{E}_2", pos="below")
    c.arrow(P, P + e, color="accent", width=1.2, label=r"\mathbf{E}", pos="right")

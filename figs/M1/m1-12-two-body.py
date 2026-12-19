"""M1, Chapter 12, fig:two-body. The vectors of the two-body problem.

The bodies 1 and 2 with masses m1 = 2 m2 (for the drawing): their positions r1 and r2 from an origin O
of an inertial frame, the relative position r = r2 - r1 from body 1 to body 2, the centre of mass C on the segment
at the distance (m2 / M) r from body 1, its position R, and the two forces of gravity F12 on 1 and F21 on 2, equal
and opposite along the line of centres. The program checks that C = (m1 r1 + m2 r2) / M.
"""

import numpy as np

from phb.figlib import WIDE, figure, style

M1, M2 = 2.0, 1.0
R1, R2 = np.array([1.2, 2.2]), np.array([4.6, 0.9])
C = (M1 * R1 + M2 * R2) / (M1 + M2)
assert np.allclose(C, R1 + M2 / (M1 + M2) * (R2 - R1))
U = (R2 - R1) / np.linalg.norm(R2 - R1)
N = 0.2 * np.array([-U[1], U[0]])          # the forces are drawn beside the line of centres

ALT = ("Two dots, body 1 (larger) and body 2, with arrows from an origin O to each of them, labelled r1 and r2. An "
       "arrow r goes from body 1 to body 2. The centre of mass C lies on the line between them, closer to body 1, with "
       "the arrow R from O. Two short arrows show the forces: on body 1 toward body 2, and on body 2 toward body 1.")


@figure("m1-12-two-body", size=(WIDE, 2.3), alt=ALT)
def two_body(c):
    o = np.array([0.0, 0.0])
    c.point(o, "O", pos="below left")
    c.arrow(o, R1, color="muted", label=r"\mathbf{r}_1", pos="left", at=0.55)
    c.arrow(o, R2, color="muted", label=r"\mathbf{r}_2", pos="below", at=0.55)
    c.arrow(o, C, color="ink", width=style.CTRL, dash="dashed", label=r"\mathbf{R}", pos="below right", at=0.7)
    c.arrow(R1, R2, color="accent", width=style.CURVE, label=r"\mathbf{r}", pos="above right", at=0.72)
    c.arrow(R1 + N, R1 + N + 0.85 * U, color="ink", width=style.CURVE, label=r"\mathbf{F}_{12}", pos="above", at=1.0)
    c.arrow(R2 + N, R2 + N - 0.85 * U, color="ink", width=style.CURVE, label=r"\mathbf{F}_{21}", pos="above", at=1.0)
    c.point(R1, r=4.2, color="ink")
    c.point(R2, r=3.0, color="ink")
    c.label(R1, r"m_1", pos="above left", gap=5)
    c.label(R2, r"m_2", pos="right", gap=4)
    c.point(C, r=2.0, hollow=True)
    c.label(C, "C", pos="below", size="footnotesize", gap=4)

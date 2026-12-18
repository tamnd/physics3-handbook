"""E1, Chapter 1, fig:chg-superposition. Superposition: the force on q is the vector sum of the forces of q1 and q2.

q1 = +2 at (0, 0) and q2 = -2 at (6, 0) act on q = +1 at (2.5, 3), in arbitrary units with k = 1. The force of q1
points away from q1 and the force of q2 towards q2, each of size |q q_i| / r_i^2. The arrows are to scale: the
sizes are 0.131 and 0.094, and the sum is drawn tip to tail and as the diagonal of the parallelogram.
"""

import math

from _e1_01 import charge

from phb.figlib import WIDE, figure, style

FORCE = "series3"   # forces in teal: the accent cannot sit beside the series colours of the charges

Q1, Q2, Q = (0.0, 0.0), (6.0, 0.0), (2.5, 3.0)
S = 15.0   # drawing units for a force of 1


def coulomb(qa, pa, qb, pb):
    """The force on the charge qb at pb from qa at pa (k = 1)."""
    dx, dy = pb[0] - pa[0], pb[1] - pa[1]
    r = math.hypot(dx, dy)
    f = qa * qb / r ** 2
    return (f * dx / r, f * dy / r)


F1 = coulomb(2.0, Q1, 1.0, Q)
F2 = coulomb(-2.0, Q2, 1.0, Q)
F = (F1[0] + F2[0], F1[1] + F2[1])
assert abs(math.hypot(*F1) - 0.1311) < 1e-3 and abs(math.hypot(*F2) - 0.0941) < 1e-3
assert F1[0] > 0 and F1[1] > 0          # away from q1
assert F2[0] > 0 and F2[1] < 0          # towards q2

ALT = ("Three charges: q1 positive at the lower left, q2 negative at the lower right, and the test charge q above "
       "them. On q, the force F1 from q1 points away from q1, and the force F2 from q2 points towards q2. F2 is "
       "also drawn again from the tip of F1, and the sum F runs from q to the tip of the second copy. A dashed "
       "parallelogram completes the picture.")


def tip(p, v):
    return (p[0] + S * v[0], p[1] + S * v[1])


@figure("e1-01-superposition", size=(WIDE, 2.5), alt=ALT)
def superposition(c):
    c.segment(Q1, Q, color="muted", width=style.CONSTR, dash="dashed")
    c.segment(Q2, Q, color="muted", width=style.CONSTR, dash="dashed")
    c.label(((Q1[0] + Q[0]) / 2, (Q1[1] + Q[1]) / 2), "r_1", pos="left", color="muted", size="small")
    c.label(((Q2[0] + Q[0]) / 2, (Q2[1] + Q[1]) / 2), "r_2", pos="right", color="muted", size="small")
    charge(c, Q1, 0.32, +1)
    charge(c, Q2, 0.32, -1)
    c.label(Q1, "q_1", pos="left", gap=12)
    c.label(Q2, "q_2", pos="right", gap=12)
    t1, t2, tf = tip(Q, F1), tip(Q, F2), tip(Q, F)
    # the parallelogram
    c.segment(t1, tf, color="muted", width=style.CTRL, dash="dashed")
    c.segment(t2, tf, color="muted", width=style.CTRL, dash="dashed")
    c.arrow(t1, tf, color=FORCE, width=style.CTRL, dash="dashed")
    c.arrow(Q, t1, color=FORCE, width=style.VECTOR)
    c.arrow(Q, t2, color=FORCE, width=style.VECTOR)
    c.arrow(Q, tf, color="ink", width=style.CURVE)
    c.label(t1, "\\mathbf{F}_1", pos="above left", color=FORCE)
    c.label(t2, "\\mathbf{F}_2", pos="below", color=FORCE)
    c.label(((t1[0] + tf[0]) / 2, (t1[1] + tf[1]) / 2), "\\mathbf{F}_2", pos="above right", color=FORCE, size="small")
    c.label(tf, "\\mathbf{F} = \\mathbf{F}_1 + \\mathbf{F}_2", pos="right")
    charge(c, Q, 0.22, +1)
    c.label(Q, "q", pos="left", gap=9)

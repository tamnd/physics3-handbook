"""M1, Chapter 9, fig:internal-forces-central. (a) Two internal forces on one line have the same lever arm about O, so
their torques cancel. (b) Equal and opposite forces on two parallel lines form a couple, whose torque does not
cancel. The program checks both cases."""

import numpy as np

from phb.figlib import FULL, figure, style

P1, P2 = np.array([1.0, 1.6]), np.array([3.4, 0.9])
U = (P2 - P1) / np.linalg.norm(P2 - P1)
F = 0.7 * U                          # the force of 2 on 1, toward 2
FOOT = P1 - (P1 @ U) * U


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


assert abs(cross(P1, F) + cross(P2, -F)) < 1e-12
N = np.array([-U[1], U[0]])
assert abs(cross(P1 + 0.3 * N, F) + cross(P2 - 0.3 * N, -F)) > 0.1

ALT = ("Two panels. Left: two particles 1 and 2 pull on each other with equal and opposite forces along the line "
       "that joins them. The line is extended as a dashed line, and a segment from the point O meets it at a right "
       "angle: one lever arm r perp for both forces. Right: two equal and opposite forces on two parallel lines, a "
       "small distance apart, with a curved arrow that shows the turn such a pair would give.")


@figure("m1-09-internal-forces-central", size=(FULL, 2.3), panels=2, alt=ALT)
def internal(a, b):
    o = np.zeros(2)
    a.segment(P1 - 1.4 * U, P2 + 0.6 * U, color="muted", width=style.CONSTR, dash="dashed")
    a.segment(o, FOOT, color="ink", width=style.CTRL)
    a.right_angle(FOOT, o, P2)
    a.label(FOOT / 2, r"r_\perp", pos="left")
    a.arrow(P1, P1 + F, color="accent", width=style.CURVE, label=r"\mathbf{F}_{12}", pos="above")
    a.arrow(P2, P2 - F, color="accent", width=style.CURVE, label=r"\mathbf{F}_{21}", pos="above")
    a.point(P1, "1", pos="below", r=2.6)
    a.point(P2, "2", pos="right", r=2.6)
    a.point(o, "O", pos="below left")
    a.caption = "forces on one line: torques cancel"
    q1, q2 = P1 + 0.32 * N, P2 - 0.32 * N
    b.segment(q1 - 0.3 * U, q2 + 0.3 * U, color="muted", width=style.CONSTR, dash="dashed")
    b.segment(q1 - 0.3 * U - 0.64 * N, q2 + 0.3 * U - 0.64 * N, color="muted", width=style.CONSTR, dash="dashed")
    b.arrow(q1, q1 + F, color="accent", width=style.CURVE, label=r"\mathbf{F}", pos="above")
    b.arrow(q2, q2 - F, color="accent", width=style.CURVE, label=r"-\mathbf{F}", pos="below")
    b.point(q1, r=2.6)
    b.point(q2, r=2.6)
    m = (P1 + P2) / 2
    b.arc(m, 0.55, 200, 330, color="ink", width=style.VECTOR, arrow="<-")
    b.point(o, "O", pos="below left")
    b.caption = "a couple: no such internal forces"

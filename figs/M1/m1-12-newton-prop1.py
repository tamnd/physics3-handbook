"""M1, Chapter 12, fig:newton-prop1. Newton's proof of the law of areas, Principia, Book 1, Proposition 1.

The body moves from A to B in one step of time. With no force it would go on to c, with Bc = AB. At B a short pull
toward S acts, and the body goes to C instead, with cC parallel to BS. The triangles SAB and SBc have equal bases on
one line and the same apex S, so equal areas; SBc and SBC have the base SB and their third points on a line parallel
to SB, so equal areas. The same step from C gives d and D. The program checks that the three shaded triangles SAB,
SBC and SCD have equal areas.
"""

import numpy as np

from phb.figlib import FULL, figure, style

S = np.array([0.0, 0.0])
A = np.array([-2.2, 1.0])
B = np.array([-0.8, 1.45])
K = 0.42                                   # the size of each pull, as a fraction of the distance to S
c_ = B + (B - A)
C = c_ + K * (S - B)
d_ = C + (C - B)
D = d_ + K * (S - C)


def area(p, q):
    return 0.5 * abs(p[0] * q[1] - p[1] * q[0])


T = [area(A, B), area(B, C), area(C, D), area(B, c_), area(C, d_)]
assert max(T) - min(T) < 1e-12

ALT = ("A point S near the bottom. A broken path of three straight steps, A to B, B to C and C to D, bends toward S "
       "at B and at C. Dashed lines continue each step straight on to points c and d, and dotted lines from c to C "
       "and from d to D are parallel to the lines from B and from C to S. The three triangles SAB, SBC and SCD are "
       "shaded and have equal areas.")


@figure("m1-12-newton-prop1", size=(FULL, 2.4), alt=ALT)
def newton_prop1(c):
    for (p, q), k in (((A, B), 0.72), ((B, C), 0.85), ((C, D), 0.72)):
        c.region([S, p, q], color="accent", k=k)
    for p in (A, B, C, D):
        c.segment(S, p, color="muted", width=style.CONSTR)
    c.segment(B, c_, color="muted", width=style.CTRL, dash="dashed")
    c.segment(C, d_, color="muted", width=style.CTRL, dash="dashed")
    c.segment(c_, C, color="muted", width=style.CTRL, dash="dotted")
    c.segment(d_, D, color="muted", width=style.CTRL, dash="dotted")
    c.path([A, B, C, D], color="accent", width=style.CURVE)
    c.point(S, r=2.6)
    c.label(S, "S", pos="below")
    for p, name, pos in ((A, "A", "left"), (B, "B", "above"), (C, "C", "above right"), (D, "D", "right")):
        c.point(p, r=2.0)
        c.label(p, name, pos=pos)
    for p, name in ((c_, "c"), (d_, "d")):
        c.point(p, r=1.6, hollow=True)
        c.label(p, name, pos="above right")

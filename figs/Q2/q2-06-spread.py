"""Q2, Chapter 6, fig:cmt-spread. (a) A|psi> for a photon at 20 degrees, split along and across |psi>. (b) A shadow.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_06 import A, act, near, split  # noqa: E402

T = math.radians(20)
PSI = (math.cos(T), math.sin(T))
NEW = tuple(act(A, PSI))
MEAN, WIDE_ = split(A, PSI)
FOOT = (MEAN * PSI[0], MEAN * PSI[1])
assert near(MEAN, 0.77, 2) and near(WIDE_, 0.64, 2) and near(math.dist(FOOT, NEW), WIDE_, 9)
F, G = (2.3, 0.35), (1.35, 1.45)
Q = (F[0] * G[0] + F[1] * G[1]) / (F[0] ** 2 + F[1] ** 2)
SH = (Q * F[0], Q * F[1])
assert Q < 1
ALT = ("Picture a: two arrows of the same length from one point, one 20 degrees above the level and one 20 degrees below it. "
       "The upper one is the state. From a point on it a red arrow at a right angle goes to the tip of the lower one. "
       "Picture b: two arrows f and g from one point. A dashed line from the tip of g meets the arrow f at a right angle "
       "and marks a red piece on it.")


@figure("q2-06-spread", size=(FULL, 2.0), panels=2, share=True, alt=ALT)
def spread(a, b):
    k = 2.7

    def at(p):
        return k * p[0], k * p[1] + 0.95

    o = at((0, 0))
    a.segment(o, at((1.12, 0)), color="light", width=style.CTRL, dash="dashed")
    a.segment(o, at(FOOT), color="muted", width=4.0)
    a.arrow(o, at(PSI), color="ink", width=style.CURVE)
    a.arrow(o, at(NEW), color="ink", width=style.CURVE)
    a.arrow(at(FOOT), at(NEW), color="accent", width=style.CURVE)
    a.right_angle(at(FOOT), o, at(NEW))
    a.label(at(PSI), r"\lvert\psi\rangle", pos="right", size="footnotesize")
    a.label(at(NEW), r"\hat{A}\,\lvert\psi\rangle", pos="right", size="footnotesize")
    a.label(at((FOOT[0] / 2, FOOT[1] / 2)), r"\langle A\rangle", pos="above left", size="footnotesize", gap=4)
    a.label(at(((FOOT[0] + NEW[0]) / 2, (FOOT[1] + NEW[1]) / 2)), r"\lvert f\rangle", pos="right", size="footnotesize", gap=4)
    b.segment((0, 0), SH, color="accent", width=4.0)
    b.arrow((0, 0), F, color="ink", width=style.CURVE)
    b.arrow((0, 0), G, color="ink", width=style.CURVE)
    b.segment(G, SH, color="muted", width=style.CTRL, dash="dashed")
    b.right_angle(SH, (0, 0), G)
    b.label(F, r"\lvert f\rangle", pos="right", size="footnotesize")
    b.label(G, r"\lvert g\rangle", pos="above", size="footnotesize")
    for c in (a, b):
        c.view(-0.3, 3.5, -0.15, 2.05)
    a.caption, b.caption = "mean and spread", "a shadow"

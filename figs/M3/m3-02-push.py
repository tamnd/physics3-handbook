"""M3, Chapter 2, fig:lag-push. The answer to fig:lag-predict: the first motion of the hanging rulers under a small
push F at the lower end. From @eq:lag-rulers with Q_1 = Q_2 = F l, theta_1'' = -(6/7) F/(m l) and theta_2'' =
(30/7) F/(m l). The bolt accelerates at l theta_1'' = -(6/7) F/m, against the push, and the lower end at
l (theta_1'' + theta_2'') = (24/7) F/m, with it. The arrows of the accelerations are drawn to scale in the accent."""

from fractions import Fraction

import numpy as np

import _m3_02 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

# the two equations at rest: 8 a1 + 3 a2 = 6 and 3 a1 + 2 a2 = 6, in units of F/(m l)
A1 = Fraction(2 * 6 - 3 * 6, 7)
A2 = Fraction(8 * 6 - 3 * 6, 7)
assert (A1, A2) == (Fraction(-6, 7), Fraction(30, 7))
BOLT, END = float(A1), float(A1 + A2)
ALT = ("The two rulers hang straight down from a nail. An arrow F pushes the lower end to the right. At the lower "
       "end a long arrow points right, marked 24 F over 7 m. At the bolt a short arrow points left, marked 6 F over "
       "7 m: the bolt starts to move against the push.")


@figure("m3-02-push", size=(0.55 * FULL, 2.6), alt=ALT)
def push(c):
    c.view(-1.15, 1.35, -2.3, 0.3)
    ph.ceiling(c, -0.4, 0.4, 0.2)
    c.segment((0, 0.2), (0, 0.0), color="ink", width=ph.PART)
    o, b, e = k.rulers(c, 0.0, 0.0)
    ph.force(c, e + (-0.6, 0.0), (0.5, 0.0), "F", pos="above", kind="push")
    s = 0.3
    c.arrow(e + (0.06, 0.0), e + (0.06 + s * END, 0.0), color="accent", width=style.VECTOR,
            label=r"\tfrac{24F}{7m}", pos="above")
    c.arrow(b + (-0.06, 0.0), b + (-0.06 + s * BOLT, 0.0), color="accent", width=style.VECTOR,
            label=r"\tfrac{6F}{7m}", pos="above")

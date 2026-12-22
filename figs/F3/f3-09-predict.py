"""F3, Chapter 9, fig:crv-predict. A field of constant length that points away from the centre.

A plane through the centre of the field E0 r-hat. Arrows of one length, 0.42, start on the circles of radius 0.75,
1.5 and 2.25 at 8, 12 and 18 directions. The small curved box lies between the circles r = 1.25 and 1.75 and the
directions 20 to 40 degrees, shaded, with the two circles through its faces dashed; an arrow enters its inner face
and an arrow of the same length leaves its outer face. The outer face is longer than the inner one by 1.75/1.25 =
1.4 in the plane (asserted), and its area on the sphere larger by the square, 1.96.
"""

import numpy as np
from _f3_09 import polar, rhat

from phb.figlib import WIDE, figure, style, tint

LEN = 0.42
R1, R2, P1, P2 = 1.25, 1.75, 20.0, 40.0
assert round(R2 / R1, 2) == 1.4 and round((R2 / R1) ** 2, 2) == 1.96

ALT = ("A plane with a dot at its centre and arrows all around it. Every arrow points straight away from the centre, "
       "and all the arrows have the same length, on three rings round the centre. Up and to the right of the centre "
       "a small shaded box with curved inner and outer sides sits between two dashed circles. One arrow enters the "
       "box through its short inner side, and an arrow of the same length leaves through its longer outer side.")


@figure("f3-09-predict", size=(WIDE, 2.95), alt=ALT)
def predict(c):
    c.view(-3.1, 3.1, -2.15, 2.15)
    c.point((0, 0), r=1.8)
    for r, n in ((0.75, 8), (1.5, 12), (2.25, 18)):
        for k in range(n):
            p = 360.0 * (k + 0.5) / n
            a = polar(r, p)
            b = a + LEN * rhat(p)
            if abs(b[1]) > 2.1:
                continue
            if r == 1.5 and P1 - 8 < p < P2 + 8:
                continue
            c.arrow(a, b, color="ink", width=style.VECTOR)
    for r in (R1, R2):
        t = np.linspace(0, 360, 181)
        pts = np.array([polar(r, x) for x in t])
        c.path(pts, color="muted", width=style.CONSTR, dash="dashed")
    ts = np.linspace(P1, P2, 31)
    box = [polar(R1, x) for x in ts] + [polar(R2, x) for x in ts[::-1]]
    c.polygon(box, color="accent", width=style.VECTOR, fill=tint("accent", 0.8))
    m = (P1 + P2) / 2
    c.arrow(polar(R1 - LEN, m), polar(R1, m), color="accent", width=style.CURVE)
    c.arrow(polar(R2, m), polar(R2 + LEN, m), color="accent", width=style.CURVE)

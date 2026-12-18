"""M1, Chapter 8, fig:predict-ball-ring. A solid ball and a ring of the same mass and radius at the top of one slope,
side by side, about to roll down from rest. The drawing is not to scale."""

import math

from _m1_08 import slope_ground, wheel

from phb.figlib import WIDE, figure

ALT = ("A slope that falls to the right. At its top a solid ball and a ring of the same size wait side by side, "
       "ready to roll down. A label says that both have the same mass M and the same radius R.")


@figure("m1-08-predict-ball-ring", size=(WIDE, 1.7), alt=ALT)
def predict(c):
    a = math.radians(16)
    L = 6.0
    p, q = (0.0, L * math.sin(a)), (L * math.cos(a), 0.0)
    slope_ground(c, p, q)
    c.segment(q, (q[0] + 0.6, 0.0))
    nx, ny = math.sin(a), math.cos(a)
    r = 0.36
    for s, kind, name in ((0.55, "ball", "ball"), (1.55, "ring", "ring")):
        ctr = (p[0] + s * math.cos(a) + r * nx, p[1] - s * math.sin(a) + r * ny)
        wheel(c, ctr, r, kind=kind)
        c.text((ctr[0], ctr[1] + r), name, pos="above")
    c.text((3.4, 1.6), "same $M$, same $R$", pos="right")

"""E4, Chapter 2, fig:mpl-far. Charges inside a sphere of radius R, and a far point P.

Units with R = 1. Six charges sit inside the sphere round O, at fixed places; the one at r' = (0.55, 0.45) is the
charge the figure follows. P is at r = (3.4, 1.3), so r = 3.64 R, outside the sphere. The segment from the charge to
P, of length |r - r'| (accent), and the angle gamma between r and r' at O. The series in powers of r'/r converges for
every P with r > R, since each charge has r' < R. Asserted: every charge inside the sphere, P outside, and gamma
at O (18.4 degrees).
"""

import math

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

CHARGES = [(1, (0.55, 0.45)), (-1, (-0.45, 0.3)), (1, (-0.2, -0.55)), (-1, (0.35, -0.35)), (1, (-0.62, -0.1)),
           (-1, (0.05, 0.68))]
RP = (0.55, 0.45)
P = (3.4, 1.3)
assert all(math.hypot(*x) < 0.95 for _, x in CHARGES) and math.hypot(*P) > 1.0
GAMMA = math.degrees(math.atan2(RP[1], RP[0]) - math.atan2(P[1], P[0]))
assert abs(GAMMA - 18.4) < 0.1

ALT = ("A grey circle of radius R round the origin O holds six small charges, plus and minus. A far point P sits "
       "outside the circle to the upper right. An arrow r runs from O to P and an arrow r' from O to one of the "
       "charges; an accent line joins that charge to P, marked with the distance between them. The small angle "
       "gamma between the two arrows is marked at O.")


@figure("e4-02-far", size=(WIDE, 1.9), alt=ALT)
def far(c):
    c.circle((0, 0), 1.0, color="muted", width=style.VECTOR, fill=tint("muted", 0.9))
    c.arrow((0, 0), (math.cos(math.radians(280)), math.sin(math.radians(280))), color="muted", width=style.CONSTR)
    c.label((0.13, -0.74), "R", pos="right", color="muted", size="footnotesize")
    for q, x in CHARGES:
        ph.charge(c, x, q, r=0.11)
    c.point((0, 0), "O", pos="below", r=1.5)
    c.arrow((0, 0), P, color="ink", width=style.VECTOR)
    c.label((P[0] * 0.55, P[1] * 0.55), "\\mathbf{r}", pos="below right")
    c.arrow((0, 0), (RP[0] * 0.86, RP[1] * 0.86), color="ink", width=style.VECTOR)
    c.label((RP[0] * 0.5, RP[1] * 0.5), "\\mathbf{r}'", pos="above left")
    c.segment((RP[0] + 0.09, RP[1] + 0.04), P, color="accent", width=style.CURVE)
    c.label(((RP[0] + P[0]) / 2, (RP[1] + P[1]) / 2), "\\lvert\\mathbf{r} - \\mathbf{r}'\\rvert", pos="above",
            color="accent")
    c.angle((0, 0), P, RP, label="\\gamma", r=15)
    c.point(P, "P", pos="right", r=1.9)

"""M1, Chapter 6, exr:pendulum-peg. A pendulum of length L is released from rest with the string horizontal. A peg P
at the distance d below the pivot O catches the string, and the bob moves on a circle of radius r = L - d about P."""

import math

from phb.figlib import HALF, figure, style, tint

L = 2.0
D = 1.3

ALT = ("A pivot O at the top. A string of length L runs horizontally to the right to the bob at rest. A dashed quarter "
       "circle shows the swing down to the lowest point, right below O. A peg P sits at the distance d below O, and "
       "a dashed small circle of radius r about P shows the path of the bob after the string meets the peg.")


@figure("m1-06-exr-pendulum-peg", size=(HALF, 2.4), alt=ALT)
def peg(c):
    o = (0.0, 0.0)
    c.segment((-0.4, 0.0), (0.4, 0.0), color="ink", width=style.VECTOR)
    c.helper((-1.05, 0.0), (-0.45, 0.0))
    for k in range(4):
        x = -0.35 + 0.22 * k
        c.segment((x, 0.0), (x + 0.15, 0.15), color="muted", width=style.CONSTR)
    c.point(o, "O", pos="below left")
    c.segment(o, (L, 0.0), color="ink", width=style.VECTOR)
    c.circle((L, 0.0), 0.1, color="ink", width=style.VECTOR, fill=tint("accent", 0.5))
    c.arc(o, L, 270, 360, color="muted", width=style.CTRL, dash="dashed")
    p = (0.0, -D)
    c.point(p, "P", pos="above left", r=2.4)
    c.circle(p, L - D, color="accent", width=style.CURVE, dash="dashed")
    c.segment(o, (0.0, -L), color="muted", width=style.CONSTR)
    c.helper((-0.1, -D), (-1.05, -D))
    c.arrow((-1.0, 0.0), (-1.0, -D), color="ink", width=style.CTRL, both=True, label="d", pos="left", at=0.5)
    c.arrow(p, (p[0] + (L - D) * math.cos(math.radians(-30)), p[1] + (L - D) * math.sin(math.radians(-30))),
            color="ink", width=style.CTRL, label="r", pos="below", at=0.6)
    c.label((L / 2, 0.0), "L", pos="above")

"""M1, Chapter 7, fig:impact-parameter-discs. Two smooth hard discs at the moment of contact (eq:contact-angle). The
numbers are chosen for the drawing, as in ex:half-ball-hit: equal radii R1 = R2, so d = R1 + R2 = 2 R1, and the impact
parameter b = d/2, so sin(alpha) = b/d = 0.5 and alpha = 30 degrees. Disc 2 leaves along the line of the centres, at
alpha to the first direction."""

import math

from _m1_07 import ball

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

R1 = R2 = 0.5
D = R1 + R2
B = 0.5 * D
ALPHA = math.asin(B / D)
assert abs(math.degrees(ALPHA) - 30.0) < 1e-9 and abs(math.sin(ALPHA) - 0.5) < 1e-12

C2 = (0.0, 0.0)
N = (math.cos(ALPHA), -math.sin(ALPHA))          # the line of the centres, from disc 1 to disc 2
C1 = (C2[0] - D * N[0], C2[1] - D * N[1])
assert abs(C1[1] - B) < 1e-12                    # disc 1 moves on the line at the distance b from the centre of disc 2

ALT = ("Two discs of the same size touch. Disc 1, on the upper left, moves to the right with the velocity v along a "
       "dashed line. A parallel dashed line goes through the centre of disc 2, which is at rest. The distance b "
       "between the two lines is marked. The line of the centres, of length d equal to R 1 plus R 2, makes the angle "
       "alpha of 30 degrees with the first direction. An arrow from disc 2 shows that it leaves along the line of "
       "the centres, at the angle alpha below the first direction.")


def add(p, v, k=1.0):
    return (p[0] + k * v[0], p[1] + k * v[1])


@figure("m1-07-impact-parameter-discs", size=(FULL, 2.2), alt=ALT)
def discs(c):
    x0 = -2.7
    c.segment((x0, C1[1]), (1.6, C1[1]), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((x0, 0.0), (1.6, 0.0), color="muted", width=style.CONSTR, dash="dashed")
    c.arrow((x0 + 0.3, C1[1]), (x0 + 1.1, C1[1]), color="accent", width=style.CURVE, label=r"\mathbf{v}",
            pos="above")
    ph.dimension(c, (x0 + 0.15, 0.0), (x0 + 0.15, B), "b")
    ball(c, C2, R2)
    ball(c, C1, R1, fill=tint("accent", 0.75))
    c.label(add(C1, (-0.2, 0.25)), "1", pos="center")
    c.label(add(C2, (0.05, -0.3)), "2", pos="center")
    c.segment(C1, C2, color="ink", width=style.VECTOR)
    c.point(C1, r=1.5)
    c.point(C2, r=1.5)
    ph.dimension(c, C1, C2, "d = R_1 + R_2", offset=-0.72)
    c.angle(C1, C2, add(C1, (1, 0)), r"\alpha", r=22)
    s = add(C2, N, R2 + 0.08)
    c.segment(C2, s, color="muted", width=style.CONSTR, dash="dashed")
    c.arrow(s, add(s, N, 0.9), color="accent", width=style.CURVE, label=r"\mathbf{v}_{2\mathrm{f}}",
            pos="right")
    c.angle(C2, add(C2, N), (1, 0), r"\alpha", r=22)

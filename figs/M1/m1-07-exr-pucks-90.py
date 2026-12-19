"""M1, Chapter 7, fig:exr-pucks-90 (exr:pucks-90). On an air table a puck at 4.0 m/s hits a puck of the same mass at
rest. After the collision the first puck moves at 30 degrees to its first path and the second at 45 degrees on the
other side. The picture of the exercise: the paths are drawn with equal lengths, so the answer speeds (2.93 and
2.07 m/s, solutions.md) are not shown."""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

U, A1, A2 = 4.0, 30.0, 45.0
# the solution of the exercise, as a check of the numbers that the solution prints
V2 = U / (math.cos(math.radians(A1)) * math.sin(math.radians(A2)) / math.sin(math.radians(A1))
          + math.cos(math.radians(A2)))
V1 = V2 * math.sin(math.radians(A2)) / math.sin(math.radians(A1))
assert round(V1, 2) == 2.93 and round(V2, 2) == 2.07 and round((V1 ** 2 + V2 ** 2) / U ** 2, 3) == 0.804
assert A1 + A2 == 75.0

ALT = ("A view from above of an air table. Puck 1 moves right at 4.0 metres per second toward puck 2, which is at "
       "rest. A dashed line continues the first path. After the collision puck 1 moves off at 30 degrees above the "
       "dashed line and puck 2 at 45 degrees below it.")

R = 0.17
L = 2.1


def unit(deg):
    return (math.cos(math.radians(deg)), math.sin(math.radians(deg)))


@figure("m1-07-exr-pucks-90", size=(WIDE, 2.2), alt=ALT)
def pucks(c):
    o = (0.0, 0.0)
    c.segment((-2.0 + R, 0), (-R - 0.05, 0), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((R + 0.05, 0), (L + 0.3, 0), color="muted", width=style.CONSTR, dash="dashed")
    ph.ball(c, (-2.0, 0), R, label="1", fill="accent")
    ph.force(c, (-2.0 + R + 0.05, 0), (0.9, 0), rf"{U:.1f}\ \mathrm{{m/s}}", pos="above")
    ph.ball(c, o, R, label="2")
    c.text((0, R + 0.08), "at rest", pos="above")
    for ang, lab, fill in ((A1, "1", "accent"), (-A2, "2", "muted")):
        d = unit(ang)
        p = (R * d[0], R * d[1])
        q = (L * d[0], L * d[1])
        ph.force(c, p, (q[0] - p[0], q[1] - p[1]), None, color="ink", width=style.CTRL)
        end = ((L + R + 0.08) * d[0], (L + R + 0.08) * d[1])
        ph.ball(c, end, R, label=lab, fill=fill)
    c.angle(o, (1, 0), unit(A1), r"30^\circ", r=30)
    c.angle(o, unit(-A2), (1, 0), r"45^\circ", r=30)

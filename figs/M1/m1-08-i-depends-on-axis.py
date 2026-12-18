"""M1, Chapter 8, fig:i-depends-on-axis. One uniform disc of mass M and radius R, four axes. Through the centre at right
angles to the disc: M R^2 / 2. Along a diameter: M R^2 / 4 (perpendicular-axis theorem). Through a point of the rim at
right angles to the disc: M R^2 / 2 + M R^2 = 3/2 M R^2. Along a tangent in the plane of the disc: M R^2 / 4 + M R^2 =
5/4 M R^2. The bars give I in units of M R^2."""

import math
from fractions import Fraction as F

from phb.figlib import WIDE, figure, style, tint

ALT = ("Four copies of the same disc, each with a different axis, and a bar under each. Axis through the centre at "
       "right angles to the disc: one half M R squared. Axis along a diameter: one quarter. Axis through the rim at "
       "right angles to the disc: three halves. Axis along a tangent in the plane of the disc: five quarters.")

VALUES = [F(1, 2), F(1, 4), F(1, 2) + 1, F(1, 4) + 1]
assert VALUES == [F(1, 2), F(1, 4), F(3, 2), F(5, 4)]
LABELS = [r"\tfrac12", r"\tfrac14", r"\tfrac32", r"\tfrac54"]


def ellipse(cx, cy, a, b, n=80):
    return [(cx + a * math.cos(2 * math.pi * i / n), cy + b * math.sin(2 * math.pi * i / n)) for i in range(n + 1)]


def axis_out(c, p):
    c.circle(p, 0.07, color="accent", width=style.VECTOR, fill="white")
    c.point(p, r=1.0, color="accent")


@figure("m1-08-i-depends-on-axis", size=(WIDE, 2.6), alt=ALT)
def axes(c):
    R, dx = 0.6, 1.75
    fill = tint("muted", 0.8)
    for i in range(4):
        o = (i * dx, 1.4)
        if i in (0, 2):
            c.circle(o, R, color="ink", width=style.VECTOR, fill=fill)
            axis_out(c, o if i == 0 else (o[0] + R, o[1]))
        else:
            c.polygon(ellipse(o[0], o[1], R, 0.22), fill=fill, color="ink", width=style.VECTOR)
            y = o[1] if i == 1 else o[1] - 0.22
            c.segment((o[0] - R - 0.3, y), (o[0] + R + 0.3, y), color="accent", width=style.VECTOR, dash="dashed")
        v = float(VALUES[i])
        x = o[0] - 0.22
        c.polygon([(x, -1.0), (x + 0.44, -1.0), (x + 0.44, -1.0 + 0.8 * v), (x, -1.0 + 0.8 * v)],
                  fill=tint("accent", 0.5), color="ink", width=style.CTRL)
        c.label((o[0], -1.0 + 0.8 * v), LABELS[i], pos="above", size="footnotesize")
    c.segment((-0.6, -1.0), (3 * dx + 0.6, -1.0), color="ink", width=style.AXIS)
    c.label((-0.4, -0.5), r"I/MR^2", pos="left")

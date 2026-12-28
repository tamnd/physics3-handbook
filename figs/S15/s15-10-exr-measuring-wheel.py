"""S15, Chapter 10, fig:rot-exr-measuring-wheel (exr:rot-measuring-wheel). A measuring wheel seen from the side,
rolling to the right along the floor, with its handle trailing up to the left and a counter on the handle. The
radius 0.159 m is marked, and a key shows the positive sense, counterclockwise from this side. The figure does not
show which way the wheel turns: the problem asks for that sign.
"""

import math

from _s15_10a import axis_mark, turn_arrow, unit, wheel
from _s15_10c import MW_R

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert f"{MW_R:.3f}" == "0.159"

R = 0.5                       # the radius of the wheel, units of the drawing
C = (0.0, R)                  # the axle
HANDLE = 128.0                # the handle leaves the axle at this angle, degrees
L_HANDLE = 1.75               # its length, units of the drawing
RADIUS = -20.0                # the marked radius, degrees: between two spokes

ALT = ("A measuring wheel seen from the side, standing on a hatched floor. Its axle is at the centre, and a long "
       "handle rises from the axle up to the left, with a small disc marked counter on it. A line from the axle to "
       "the rim, down to the right, is marked r equals 0.159 m. An arrow above the wheel points to the right and is "
       "marked rolls. At the upper right, a small curved arrow round a plus sign shows that a counterclockwise "
       "turn is positive.")


@figure("s15-10-exr-measuring-wheel", size=(3.2, 2.0), alt=ALT)
def measuring_wheel(c):
    ph.ground(c, -1.55, 1.55, 0.0)
    u = unit(HANDLE)
    top = (C[0] + L_HANDLE * u[0], C[1] + L_HANDLE * u[1])
    c.segment(C, top, color="ink", width=style.CURVE)
    n = unit(HANDLE + 90)
    c.segment((top[0] - 0.14 * n[0], top[1] - 0.14 * n[1]), (top[0] + 0.14 * n[0], top[1] + 0.14 * n[1]),
              color="ink", width=style.CURVE)
    m = (C[0] + 0.62 * L_HANDLE * u[0], C[1] + 0.62 * L_HANDLE * u[1])
    c.circle(m, 0.11, color="ink", width=style.VECTOR, fill="light")
    c.text((m[0] - 0.14, m[1]), "counter", pos="left")
    wheel(c, C, R, spokes=8)
    d = unit(RADIUS)
    c.segment(C, (C[0] + 0.9 * R * d[0], C[1] + 0.9 * R * d[1]), color="accent", width=style.VECTOR)
    axis_mark(c, C, 0.024)
    c.label((C[0] + R * d[0], C[1] + R * d[1]), r"r = 0.159\,\mathrm{m}", pos="right", gap=6)
    c.arrow((-0.25, 1.22), (0.55, 1.22), color="accent")
    c.text((0.55, 1.22), "rolls", pos="right")
    k = (1.35, 1.75)
    turn_arrow(c, k, 0.16, -50, 230, color="ink")
    c.label(k, "+", pos="center")

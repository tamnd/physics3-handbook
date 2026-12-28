"""R1, Chapter 5, fig:std-world-lines and eq:std-tilt. World lines on the diagram of a frame S, x and ct in metres.

A clock at rest at x = 2 m (upright). A body from the origin at 0.5c, x = 0.5 ct, which leans by arctan 0.5 = 26.6
degrees (the angle is marked). A body from the origin at 0.3c to the left, x = -0.3 ct. A body at rest at x = -3 m at
ct = 0 with a constant proper acceleration a = 0.3 per metre: x = -3 + (sqrt(1 + (a ct)^2) - 1)/a, which leans more
as it goes and reaches 0.72c at ct = 3.5 m. The two rays of light from the origin, dashed, at 45 degrees.
"""

import math

from _r1_05 import axes_st, light, ticks_st

from phb.figlib import FULL, figure, style

TOP = 3.5
A_ACC = 0.3
assert round(math.degrees(math.atan(0.5)), 1) == 26.6


def accel(ct: float) -> float:
    return -3.0 + (math.sqrt(1.0 + (A_ACC * ct) ** 2) - 1.0) / A_ACC


def accel_speed(ct: float) -> float:
    return A_ACC * ct / math.sqrt(1.0 + (A_ACC * ct) ** 2)


assert round(accel_speed(TOP), 2) == 0.72 and accel(TOP) < -0.3 * TOP - 0.4

ALT = ("A spacetime diagram with x across from minus 3 to 3 metres and c t up from 0 to 3.5 metres. A clock at rest "
       "at x equal to 2 has an upright world line. A body at 0.5 c leaves the origin and leans to the right; the "
       "angle theta between it and the time axis is marked. A body at 0.3 c leaves the origin and leans a little to "
       "the left. A body that starts at rest at x equal to minus 3 has a curved world line that bends to the right "
       "as it speeds up. Two grey dashed rays of light leave the origin at 45 degrees, one to each side. Every "
       "world line is steeper than the rays.")


@figure("r1-05-world-lines", size=(FULL, 2.6), alt=ALT)
def world_lines(c):
    c.view(-4.2, 4.6, -0.6, 4.1)
    axes_st(c, -3.6, 3.3, 0.0, TOP + 0.1)
    ticks_st(c, xs=(-3, -2, -1, 1, 2, 3), ys=(1, 2, 3))
    light(c, (0.0, 0.0), (3.3, 3.3))
    light(c, (0.0, 0.0), (-3.6, 3.6))
    c.path([(2.0, 0.0), (2.0, TOP)], color="ink", width=style.CURVE)
    c.path([(0.0, 0.0), (0.5 * TOP, TOP)], color="accent", width=style.CURVE)
    c.path([(0.0, 0.0), (-0.3 * TOP, TOP)], color="accent", width=style.CURVE)
    n = 120
    c.path([(accel(TOP * i / n), TOP * i / n) for i in range(n + 1)], color="ink", width=style.CURVE)
    c.angle((0.0, 0.0), (0.5, 1.0), (0.0, 1.0), label=r"\theta", r=22.0)
    c.text((2.0, TOP), "at rest", pos="right", gap=4)
    c.label((0.5 * TOP, TOP), "0.5c", pos="above", color="accent", gap=3)
    c.label((-0.3 * TOP, TOP), "0.3c", pos="above", color="accent", gap=3)
    c.text((accel(0.8), 0.8), "speeding up", pos="right", gap=4)
    c.text((3.3, 3.3), "light", pos="right", gap=3)

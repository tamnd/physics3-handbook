"""S15, Chapter 10, fig:rot-clock. A clock face at 12:15. In the 15 min since 12:00, the minute hand has turned
through pi/2 rad (a quarter turn) and the hour hand through pi/24 rad, both clockwise (_s15_10b.CLK_*).
"""

import math

import numpy as np

from _s15_10b import CLK_DHOUR, CLK_DMIN, axis_mark, turn_arrow, unit

from phb.figlib import figure, style

assert abs(CLK_DMIN - math.pi / 2) < 1e-12 and abs(CLK_DHOUR - math.pi / 24) < 1e-12

A_MIN = 90.0 - math.degrees(CLK_DMIN)     # the minute hand at 12:15, degrees
A_HOUR = 90.0 - math.degrees(CLK_DHOUR)   # the hour hand at 12:15

ALT = ("A round clock face with twelve marks, the marks at 12, 3, 6 and 9 longer. The minute hand points to 3 and "
       "the short hour hand points a little past 12. A curved arrow inside the face runs clockwise from 12 to 3, "
       "marked pi over 2. A small curved arrow beyond the tip of the hour hand runs clockwise from 12 to the hour "
       "hand, marked pi over 24.")


@figure("s15-10-clock", size=(2.4, 2.1), alt=ALT)
def clock(c):
    o = np.zeros(2)
    c.circle((0.0, 0.0), 1.0, color="ink", width=style.CURVE)
    for k in range(12):
        u = unit(90.0 - 30.0 * k)
        c.path([tuple(0.9 * u if k % 3 else 0.84 * u), tuple(u)], color="ink", width=style.VECTOR)
    c.path([(0.0, 0.0), tuple(0.8 * unit(A_MIN))], color="ink", width=2.2)
    c.path([(0.0, 0.0), tuple(0.48 * unit(A_HOUR))], color="ink", width=3.0)
    axis_mark(c, o, 0.045)
    turn_arrow(c, o, 0.66, A_MIN + 4.0, 86.0, ccw=False, color="accent")
    c.label(tuple(0.66 * unit(45.0)), r"\pi/2", pos=225.0, gap=3)
    turn_arrow(c, o, 0.56, A_HOUR, 90.0, ccw=False, color="accent")
    c.label((0.0, 0.56), r"\pi/24", pos="left", gap=3)

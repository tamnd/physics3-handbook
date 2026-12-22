"""S14, Chapter 1, fig:msr-exr-speedometer. The dial of a speedometer (exr:msr-speedometer).

The dial runs from 0 to 140 km/h over 240 degrees, with a mark every 10 km/h and a number every 20 km/h. The pointer
is at 65 km/h, midway between the marks at 60 and 70. The answer: 65 km/h +- 5 km/h, or 18 m/s +- 1 m/s.
"""

import math

from phb.figlib import figure, style

VMAX, SWEEP, START = 140, 240.0, 210.0
V = 65.0
R = 1.0

ALT = ("A round dial with marks every 10 and the numbers 0, 20, 40 up to 140 around it, and km/h written in the "
       "middle. The pointer points between the marks at 60 and 70.")


def angle(v):
    return math.radians(START - SWEEP * v / VMAX)


@figure("s14-01-exr-speedometer", size=(3.2, 2.4), alt=ALT)
def dial(c):
    c.circle((0, 0), 1.18, color="ink", width=style.VECTOR, fill="white")
    for v in range(0, VMAX + 1, 10):
        a = angle(v)
        long = v % 20 == 0
        r0 = R - (0.16 if long else 0.09)
        c.path([(r0 * math.cos(a), r0 * math.sin(a)), (R * math.cos(a), R * math.sin(a))], color="ink",
               width=style.VECTOR if long else style.AXIS)
        if long:
            c.label((0.68 * math.cos(a), 0.68 * math.sin(a)), str(v), pos="center", size="footnotesize", tick=True)
    a = angle(V)
    c.path([(-0.15 * math.cos(a), -0.15 * math.sin(a)), (0.9 * math.cos(a), 0.9 * math.sin(a))], color="accent",
           width=style.CURVE * 1.5)
    c.point((0, 0), color="ink", r=3.0)
    c.label((0, -0.45), r"\mathrm{km/h}", pos="center")

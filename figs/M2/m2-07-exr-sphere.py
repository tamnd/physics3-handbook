"""M2, Chapter 7, fig:trw-exr-sphere, for exr:trw-speaker.

A small source at the centre of two spheres (drawn as circles) of radius r and 2r, and two lines from the source that
mark a cone. The cone cuts a patch of area A from the first sphere and 4A from the second, so the same power crosses
four times the area and the intensity there is a quarter.
"""

import math

from phb.figlib import FULL, figure, style

HALF = math.radians(18)

ALT = ("A dot, the source, at the centre of two circles, one of radius r and one of radius 2 r. Two straight lines "
       "from the source open to the right at a small angle. They cut a short arc from the small circle, marked A, "
       "and an arc twice as long from the large circle, marked 4 A.")


@figure("m2-07-exr-sphere", size=(FULL * 0.6, 2.4), alt=ALT)
def sphere(c):
    c.view(-2.3, 2.6, -2.2, 2.2)
    for r in (1.0, 2.0):
        c.circle((0, 0), r, color="ink", width=style.CTRL)
        c.arc((0, 0), r, -math.degrees(HALF), math.degrees(HALF), color="accent", width=2.4)
    for s in (1, -1):
        c.segment((0, 0), (2.25 * math.cos(HALF), s * 2.25 * math.sin(HALF)), color="ink", width=style.VECTOR)
    c.point((0, 0), r=2.2, color="ink")
    c.label((1.0, 0), "A", pos="right", gap=3)
    c.label((2.0, 0), "4A", pos="right", gap=3)
    a = math.radians(135)
    c.segment((0, 0), (math.cos(a), math.sin(a)), color="muted", width=style.CTRL)
    c.label((0.5 * math.cos(a), 0.5 * math.sin(a)), "r", pos="below left", gap=2)
    a = math.radians(225)
    c.segment((0, 0), (2 * math.cos(a), 2 * math.sin(a)), color="muted", width=style.CTRL)
    c.label((1.4 * math.cos(a), 1.4 * math.sin(a)), "2r", pos="above left", gap=2)

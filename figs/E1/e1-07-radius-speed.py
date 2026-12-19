"""E1, Chapter 7, fig:mag-radius-speed. Three protons from P with the speeds v, 2v, 3v, in B into the page.

r = m v/(q B), so the radii are 1, 2 and 3 units; all three have the same period. After the time t each has turned
through the angle omega t, so its place is r (sin(omega t), 1 - cos(omega t)) from P: the three places lie on one
ray from P. The dots mark the places after each eighth of a period, and dashed rays join the dots of equal time.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from _e1_07 import charge, crosses

RADII = (0.5, 1.0, 1.5)


def place(r, phi):
    return r * np.array([math.sin(phi), 1 - math.cos(phi)])


# the places at one time lie on a ray from P
p1, p3 = place(RADII[0], 1.0), place(RADII[2], 1.0)
assert abs(p1[0] * p3[1] - p1[1] * p3[0]) < 1e-12

ALT = ("A region of crosses, a field into the page. From the point P at the bottom, three protons start to the "
       "right with the speeds v, 2v and 3v. They move on three circles that all touch at P, with radii in the ratio "
       "1 to 2 to 3, against the turn of a clock. Dots on each circle mark the places after each eighth of a "
       "period. Dashed lines from P join the dots of the same time: the dots of each time lie on one straight line "
       "from P.")


@figure("e1-07-radius-speed", size=(WIDE * 0.75, 2.6), alt=ALT)
def radius_speed(c):
    crosses(c, -1.75, 1.75, -0.25, 3.25, step=0.5, size=0.04)
    for r, name in zip(RADII, ("v", "2v", "3v"), strict=True):
        c.circle((0, r), r, color="ink", width=style.VECTOR)
        for k in range(1, 8):
            c.point(place(r, k * math.pi / 4), r=1.8, color="ink")
        c.label((r * 0.75, 0), name, pos="below", size="small")
    for k in (1, 2, 3):
        q = place(RADII[2], k * math.pi / 4)
        c.segment((0, 0), q, color="muted", width=style.CTRL, dash="dashed")
    c.arrow((0.12, 0), (0.55, 0), color="ink", width=style.VECTOR)
    charge(c, (0, 0), 1, r=0.1)
    c.label((-0.08, -0.08), "P", pos="below left")
    c.label((1.8, 3.25), r"\mathbf{B}", pos="right", color="accent")

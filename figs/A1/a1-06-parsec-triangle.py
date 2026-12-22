"""A1, Chapter 6, fig:dst-parsec. The parsec: the distance at which 1 au, square to the line of sight, spans 1
arcsecond.

The right triangle has the Sun and the Earth 1 au apart at the right angle, and the star at the far corner, where the
angle is 1 arcsecond. Then d = 1 au / tan(1") = 206264.8 au = 648000/pi au (IAU 2015 Resolution B2), 3.0857e16 m
and 3.2616 light-years. The drawing makes the angle about 9 degrees, so it is not to scale: at the true scale, with
1 au drawn 1 mm long, the star would be 206 m away.
"""

import math

import numpy as np

import _a1_06 as k
from phb.figlib import WIDE, figure, style

assert round(1 / math.tan(math.radians(1 / 3600)), 1) == round(k.PC_AU, 1) == 206264.8
assert abs(k.PC_AU * 1e-3 - 206) < 0.5            # metres, at 1 au = 1 mm
H, L = 0.55, 3.6
SUN, EARTH, STAR = np.array([0.0, 0.0]), np.array([0.0, H]), np.array([L, 0.0])

ALT = ("A long thin right triangle. At its left the Sun, and above it the Earth, 1 au away; the right angle is at the "
       "Sun. Far to the right is a star, where the two long sides meet at an angle of 1 arcsecond. The long side from "
       "the Sun to the star is 1 parsec, 206 265 au. The figure is not to scale.")


@figure("a1-06-parsec-triangle", size=(WIDE, 1.25), alt=ALT)
def parsec(c):
    c.polygon([SUN, EARTH, STAR], color="ink", width=style.VECTOR)
    c.path([SUN, EARTH], color="ink", width=style.CURVE)
    c.right_angle(SUN, STAR, EARTH)
    k.sun(c, SUN, r=0.07, ray=0.045)
    c.text(SUN + (-0.14, 0.0), "Sun", pos="left", gap=2)
    c.circle(EARTH, 0.045, color="ink", width=style.VECTOR, fill="ink!35")
    c.text(EARTH + (-0.08, 0.0), "Earth", pos="left", gap=2)
    k.star(c, STAR, 0.5)
    c.text(STAR + (0.06, 0.0), "star", pos="right", gap=3)
    c.label((0.0, H / 2), r"1\ \mathrm{au}", pos="right", gap=4)
    c.angle(STAR, EARTH, SUN, r=70)
    c.label(STAR + (-1.25, 0.08), "1''", pos="center")
    c.brace((L, -0.12), (0.0, -0.12), r"1\ \mathrm{pc} = 206\,265\ \mathrm{au}")
    k.not_to_scale(c, (1.8, 0.62))

"""A1, Chapter 5, fig:spc-exr-earth-orbit. The figure of exr:spc-earth-orbit: the orbit of the Earth seen from the north
of the ecliptic, with the Earth at four places A, B, C and D a quarter of a year apart, and a star far away in the
plane of the orbit, off to the right. A sketch not to scale: the star is drawn as an arrow to its direction.

The Earth goes around anticlockwise, as seen from the north, at 29.8 km/s (ex:sky-orbit-speed). At A and C its
velocity is across the line to the star; at B it moves away from the star and at D towards it. The program checks the
part of the velocity along the direction to the star at the four places: 0, -29.8, 0 and +29.8 km/s towards the star.
"""

import math

import _a1_05 as k
from phb.figlib import HALF, figure

V_E = 29.8
R = 0.8
PLACES = [("A", 0.0), ("B", 90.0), ("C", 180.0), ("D", 270.0)]
TOWARDS = [round(-V_E * math.sin(math.radians(a)), 1) + 0.0 for _, a in PLACES]
assert TOWARDS == [0.0, -29.8, 0.0, 29.8]

ALT = ("A sketch, not to scale. The Sun at the centre of a circle, the orbit of the Earth, which the Earth goes around "
       "anticlockwise. The Earth is drawn at four places a quarter of the circle apart: A on the "
       "right, B at the top, C on the left and D at the bottom, each with a short arrow along the circle for its "
       "velocity. A long arrow on the right points to a far star.")


@figure("a1-05-exr-earth-orbit", size=(HALF, 2.0), alt=ALT)
def exr_earth_orbit(c):
    c.circle((0, 0), R, color="muted", width=0.6)
    k.sun(c, (0, 0), r=0.09, ray=0.06)
    for name, a in PLACES:
        t = math.radians(a)
        p = (R * math.cos(t), R * math.sin(t))
        c.point(p, color="ink", r=2.2)
        c.arrow(p, (p[0] - 0.35 * math.sin(t), p[1] + 0.35 * math.cos(t)), color="ink", width=0.8)
        out = {"A": "below right", "B": "above right", "C": "above left", "D": "below left"}[name]
        c.label(p, name, pos=out, gap=3)
    c.arrow((R + 0.25, 0), (R + 1.1, 0), color="ink", width=0.6)
    c.text((R + 1.1, 0), "to the star", pos="above left", gap=3)
    k.not_to_scale(c, (0, -R - 0.32))

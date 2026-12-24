"""B1, Chapter 10, fig:col-exr-fish, exr:col-fish. A fish 1.0 m under a flat surface; a ray from a bird meets the
surface at 60 degrees from the normal and goes on to the fish at 40.5 degrees (not labelled: the exercise asks for
it). The dashed line continues the ray in the water back up into the air: the fish sees the bird along it."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_10 import snell

ALT = ("A horizontal line, with air above and water below. A dot below the line is labelled fish, and a dimension "
       "line from the surface down to it is labelled 1.0 m. A ray comes from a dot labelled bird at the upper left, "
       "meets the surface at an angle labelled 60° from a dashed normal, and bends down to the fish, closer to the "
       "normal. A dashed line goes on from the surface along the line of the ray in the water, up and to the left, "
       "steeper than the true ray.")

TW = snell(60.0, 1.0, 1.333)
FISH = (0.0, -1.0)
P = (-math.tan(math.radians(TW)), 0.0)
BIRD = (P[0] - 2.0 * math.sin(math.radians(60)), 2.0 * math.cos(math.radians(60)))
SEEN = (P[0] - 1.5 * math.sin(math.radians(TW)), 1.5 * math.cos(math.radians(TW)))
assert round(TW, 1) == 40.5


@figure("b1-10-exr-fish", size=(3.6, 2.4), alt=ALT)
def fish(c):
    c.region([(-3.2, 0), (0.9, 0), (0.9, -1.3), (-3.2, -1.3)], color="accent", k=0.85)
    c.segment((-3.2, 0), (0.9, 0), color="ink", width=1.0)
    c.text((0.85, 0.05), "air", pos="above left")
    c.text((0.85, -1.25), "water", pos="above left")
    c.segment((P[0], -0.9), (P[0], 1.2), color="muted", width=0.6, dash="dashed")
    c.segment(P, SEEN, color="muted", width=0.6, dash="dashed")
    c.arrow(BIRD, P, color="accent", width=1.2)
    c.arrow(P, FISH, color="accent", width=1.2)
    c.angle(P, (P[0], 1.2), BIRD, r=20)
    c.label((P[0] - 0.26, 0.7), r"60^\circ", pos="center")
    c.point(BIRD, r=2.4)
    c.text(BIRD, "bird", pos="below left")
    c.point(FISH, r=2.4)
    c.text(FISH, "fish", pos="below left")
    ph.dimension(c, (0.45, 0.0), (0.45, -1.0))
    c.label((0.45, -0.5), r"1.0\,\mathrm{m}", pos="right")
    c.view(-3.3, 1.4, -1.4, 1.4)

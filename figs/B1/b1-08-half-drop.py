"""B1, Chapter 8, fig:srf-half-drop, Section 2 (the pressure inside a drop). The upper half of a spherical drop of
radius R, seen a little from above, so that the circle of the cut is an ellipse. The pressure step
dp = p_in - p_out pushes the half up over the area pi R^2 of the cut; the surface pulls it down along the circle of
the cut, with gamma on each metre of the length 2 pi R. The balance dp pi R^2 = 2 pi R gamma is eq:srf-laplace."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("The upper half of a round drop, shaded, sitting on its flat face of cut, which is drawn as a flat ellipse. "
       "Inside the dome is the label p_in, and outside it the label p_out. Three arrows under the flat face point "
       "up at it, labelled delta p. Small arrows at the rim of the ellipse point down, labelled gamma, and the rim is "
       "labelled 2 pi R. A double arrow from the centre of the ellipse to its right end is labelled R, and the flat "
       "face is labelled pi R squared.")

R, K = 1.0, 0.3       # the radius, and the flattening of the circle of the cut seen from a little above


def rim(a):
    return (R * math.cos(a), K * R * math.sin(a))


@figure("b1-08-half-drop", size=(3.4, 2.4), alt=ALT)
def half_drop(c):
    dome = [(R * math.cos(t), R * math.sin(t)) for t in [math.pi * k / 90 for k in range(91)]]
    front = [rim(-math.pi * k / 90) for k in range(91)]
    c.region(dome + front[::-1][1:], color="accent", k=0.82)
    c.region([rim(2 * math.pi * k / 120) for k in range(120)], color="accent", k=0.65)
    c.curve(dome, color="accent", width=1.2)
    c.path([rim(2 * math.pi * k / 120) for k in range(121)], color="accent", width=1.0)
    for x in (-0.55, 0.0, 0.55):
        c.arrow((x, -0.95), (x, -0.42 if x else -0.33), color="ink", width=1.0)
    c.label((0.55, -0.95), r"\Delta p", pos="right")
    for a in (180, 220, 255, 285, 320, 0):
        x, y = rim(math.radians(a))
        c.arrow((x, y), (x, y - 0.38), color="accent", width=0.8)
    c.label((R, -0.38), r"\gamma", pos="right")
    c.label((-1.04, 0.0), r"2\pi R", pos="left")
    ph.dimension(c, (0.0, 0.0), (R, 0.0), None, offset=0.0)
    c.label((0.5 * R, 0.0), "R", pos="above")
    c.label((-0.45, 0.07), r"\pi R^2", pos="center")
    c.label((0.0, 0.58), r"p_\mathrm{in}", pos="center")
    c.label((1.05, 0.85), r"p_\mathrm{out}", pos="right")
    c.view(-1.55, 1.75, -1.1, 1.15)

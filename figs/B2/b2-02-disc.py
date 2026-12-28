"""B2, Chapter 2, fig:ebl-disc, Section 1 (sunlight). Parallel sunlight from the left falls on the disc of the Earth,
of area pi R^2, drawn as a dashed ellipse in front of the sphere, and the turning sphere of area 4 pi R^2 shares it.
The half away from the Sun is shaded as the night. A drawing, not to scale."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

X, R = 3.2, 1.0                              # the centre and the radius of the Earth
YS = (-0.8, -0.4, 0.0, 0.4, 0.8)             # the heights of the rays drawn

ALT = ("A drawing of five parallel arrows of sunlight coming from the left. They pass a dashed upright ellipse, "
       "the disc labelled pi R squared, and end on the left half of a circle, the Earth. The right half of the "
       "circle is shaded and labelled night, the left half day. The circle is labelled 4 pi R squared.")


@figure("b2-02-disc", size=(4.1, 2.1), aspect="equal", alt=ALT)
def disc(c):
    half = [(X + R * math.cos(t), R * math.sin(t)) for t in [math.radians(a) for a in range(-90, 91, 5)]]
    c.region(half + [(X, R), (X, -R)], color="ink", k=0.7)
    c.circle((X, 0), R, color="ink", width=0.8)
    c.segment((X, -R), (X, R), color="ink", width=0.4, dash="dashed")
    ph.ellipse(c, (1.4, 0), 0.22, R, color="series2", dash="dashed", width=0.8)
    for y in YS:
        c.arrow((-0.6, y), (X - math.sqrt(R * R - y * y), y), color="series2", width=0.8)
    c.text((-0.6, 1.0), "sunlight", pos="right")
    c.label((1.4, -1.05), "\\pi R^2", pos="below")
    c.label((X + 0.75, -0.95), "4\\pi R^2", pos="below right")
    c.text((X - 0.45, 0.2), "day", pos="center")
    c.text((X + 0.5, 0.2), "night", pos="center")

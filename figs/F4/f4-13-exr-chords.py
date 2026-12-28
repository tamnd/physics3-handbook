"""F4, Chapter 13, fig:var-exr-chords. Galileo's chords: equal times down every chord from the top of a circle.

A vertical circle of diameter D = 1 (drawing units), its top point at the origin. Chords from the top at 0, 30, 50
and 70 degrees to the vertical, of length D cos(alpha). A bead on a chord has the acceleration g cos(alpha), so all
arrive in sqrt(2 D/g). At any moment the beads are at the same fraction of their chords, so they lie on a smaller
circle through the top (dashed): drawn at the fraction 0.45 of the distance, 0.67 of the time.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

D = 1.0
ANGLES = (0.0, 30.0, 50.0, 70.0)
F = 0.45

ALT = ("A vertical circle with its diameter D marked. From its top point, four straight chords run down to the "
       "circle: one straight down along the diameter, and three slanted to the right at 30, 50 and 70 degrees. A dot "
       "on each chord marks a bead part way down, and the four dots lie on a smaller dashed circle that also passes "
       "through the top. The angle alpha is marked between the vertical and one chord.")


def end(deg, k=1.0):
    a = math.radians(deg)
    return k * D * math.cos(a) * np.array([math.sin(a), -math.cos(a)])


for deg in ANGLES:
    assert abs(np.linalg.norm(end(deg) - (0, -D / 2)) - D / 2) < 1e-12


@figure("f4-13-exr-chords", size=(3.1, 2.4), alt=ALT)
def chords(c):
    c.circle((0, -D / 2), D / 2, color="ink", width=style.CURVE)
    c.circle((0, -F * D / 2), F * D / 2, color="muted", width=style.CTRL, dash="dashed")
    for deg in ANGLES:
        c.path([(0, 0), end(deg)], color="ink", width=style.VECTOR)
        c.point(end(deg, F), r=2.2, color="accent")
    c.point((0, 0), r=2.2)
    c.angle((0, 0), (0, -1), end(50.0), "\\alpha", r=16)
    ph.dimension(c, (0, 0), (0, -D), "D", offset=-0.62)

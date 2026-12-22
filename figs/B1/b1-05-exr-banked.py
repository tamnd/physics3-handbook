"""B1, Chapter 5, fig:bik-exr-banked, problem exr:bik-velodrome. A rider in the bend of a banked track from behind:
the surface makes the angle beta with the horizontal (drawn at 42 degrees), the centre of the bend is to the left,
and the bicycle leans by phi from the vertical (drawn at 30 degrees, a speed below that of part (a))."""

import math

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_05 import rear, rot

BETA, PHI = 42.0, 30.0
S = np.array([math.cos(math.radians(BETA)), math.sin(math.radians(BETA))])
assert PHI < BETA

ALT = ("A bicycle and its rider seen from behind, on a hatched surface that rises to the right at the angle beta "
       "from a dashed horizontal line. The bicycle leans to the left by the angle phi from a dashed vertical line "
       "through the contact; a thin line joins the name phi, on the right, to this angle. At the top left, an "
       "arrow points to the left, with the words centre of the bend.")


@figure("b1-05-exr-banked", size=(3.0, 2.6), alt=ALT)
def exr_banked(c):
    ph.surface(c, -0.75 * S, 1.1 * S)
    rear(c, (0, 0), PHI, cm=False)
    c.helper((0, 0), (0, 1.5))
    c.helper((0, 0), (0.95, 0))
    c.angle((0, 0), (1, 0), S, label=r"\beta", r=30)
    c.angle((0, 0), (0, 1), rot((0, 1), PHI), r=34)
    c.segment(0.47 * rot((0, 1), PHI / 2), (0.3, 0.62), color="muted", width=0.5)    # 34 pt is about 0.47 m
    c.label((0.3, 0.62), r"\phi", pos="right")
    c.point((0, 0), r=2.0)
    c.arrow((-0.75, 1.8), (-1.2, 1.8), color="ink")
    c.text((-1.2, 1.8), "centre of the bend", pos="below right")
    c.view(-1.25, 1.0, -0.7, 1.9)

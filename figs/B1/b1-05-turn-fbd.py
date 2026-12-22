"""B1, Chapter 5, fig:bik-turn-fbd, Section 2 (turning). The free-body diagram of a bicycle and its rider in a steady
turn to the left, from behind, drawn at a lean of 30 degrees. The weight m g acts at the centre of mass, at h from
the contact line; the ground pushes up with F_N = m g and toward the centre with F_f = F_N tan(phi) (eq:bik-lean).
The dashed arrow is the sum of F_N and F_f; the assert checks that it points along the bicycle."""

import math

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_05 import rear, rot

PHI = 30.0
FN = 0.6                                   # drawing units for m g and F_N
FF = FN * math.tan(math.radians(PHI))
SUM = np.array([-FF, FN])
UP = rot((0, 1), PHI)
assert abs(SUM @ np.array([UP[1], -UP[0]])) < 1e-12 and SUM @ UP > 0

ALT = ("A bicycle and its rider seen from behind, leaning to the left on a hatched ground, with the words centre of "
       "the turn and an arrow pointing to the left. A dashed vertical line rises from the contact, and the bicycle "
       "makes the angle phi with it; the distance h runs along the bicycle to the centre of mass. An arrow labelled "
       "m g points down from the centre of mass. From the contact an arrow labelled F N points up and an arrow "
       "labelled F f points to the left. A dashed arrow from the contact, their sum, points up along the bicycle.")


@figure("b1-05-turn-fbd", size=(2.8, 2.6), alt=ALT)
def turn_fbd(c):
    ph.ground(c, -1.2, 0.55, 0.0)
    pts = rear(c, (0, 0), PHI, color="muted", cm=False)
    cm = pts["cm"]
    c.helper((0, 0), (0, 1.45))
    c.angle((0, 0), (0, 1), UP, r=20)
    c.label((-0.045, 0.256), r"\phi", pos="center")    # in the wedge, below the leg of the rider
    ph.dimension(c, (0, 0), cm, "h", offset=-0.55)
    ph.cm_mark(c, cm, r=0.05)
    ph.force(c, cm, (0, -FN), "m g", kind="weight")
    ph.force(c, (0, 0), (0, FN), r"F_\mathrm{N}", kind="normal", pos="right")
    ph.force(c, (0, 0), (-FF, 0), r"F_\mathrm{f}", kind="friction", pos="above")
    c.arrow((0, 0), SUM, color="ink", dash="dashed", width=1.0)
    c.arrow((-0.75, -0.32), (-1.2, -0.32), color="ink")
    c.text((-0.75, -0.32), "centre of the turn", pos="right")

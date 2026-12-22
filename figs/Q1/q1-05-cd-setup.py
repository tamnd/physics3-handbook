"""Q1, Chapter 5, fig:xry-cd-setup. The CD lab seen from above: a red laser of 650 nm sends its beam through a
hole in a card to a CD that stands parallel to the card at L = 80 mm. The orders n = 1 and 2 of the tracks,
d = 1.6 um, come back to the card at x = L tan(theta_n), by eq:cri-grating; D_n is the distance between the two spots
of order n. One unit of the drawing is 20 mm, so the drawing is to scale."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from phb.figlib import FULL, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A view from above. A horizontal line labelled card has a small gap at its middle. Below the gap a small box "
       "labelled laser sends a beam straight up through the gap to a thick horizontal bar labelled CD, a distance L "
       "above the card. From the point where the beam meets the bar, four rays go down to the card and end in dots: "
       "one at a small angle and one at a larger angle on each side of the beam. The two dots on the right are "
       "labelled n = 1 and n = 2. The angle between the beam and the inner ray on the right is labelled theta 1. "
       "Below the card, double arrows mark D 1 between the two inner dots and D 2 between the two outer dots.")

UNIT = 20.0                                     # mm in one unit of the drawing
LAM, D_CD, L_MM = 650e-9, 1.6e-6, 80.0
L = L_MM / UNIT
X = [L * math.tan(math.asin(n * LAM / D_CD)) for n in (1, 2)]
assert [f"{2 * x * UNIT:.1f}" for x in X] == ["71.1", "223.0"]
EDGE = 5.95


@figure("q1-05-cd-setup", size=(FULL, 2.9), alt=ALT)
def cd_setup(c):
    s = (0.0, L)
    c.segment((-EDGE, 0), (-0.12, 0), color="ink", width=style.CURVE)
    c.segment((0.12, 0), (EDGE, 0), color="ink", width=style.CURVE)
    c.text((-3.4, 0), "card", pos="below", gap=4)
    c.region([(-5.25, L), (0.75, L), (0.75, L + 0.14), (-5.25, L + 0.14)], color="ink", k=0.55)
    c.text((-5.25, L + 0.14), "CD", pos="above right", gap=3)
    c.region([(-0.25, -0.3), (0.25, -0.3), (0.25, -1.05), (-0.25, -1.05)], color="ink", k=0.8)
    c.text((0.25, -0.65), "laser", pos="right", gap=4)
    c.arrow((0.0, -0.3), (0.0, L * 0.55), color="accent", width=style.VECTOR)
    c.segment((0.0, L * 0.5), s, color="accent", width=style.VECTOR)
    for x in X:
        for sign in (1, -1):
            c.arrow(s, (sign * x, 0.0), color="accent", width=style.VECTOR)
            c.point((sign * x, 0.0), r=1.8, color="ink")
    c.label((X[0], 0.0), "n = 1", pos="above right", gap=4)
    c.label((X[1], 0.0), "n = 2", pos="above right", gap=4)
    c.angle(s, (0.0, 0.0), (X[0], 0.0), r=48, label=r"\theta_1")
    ph.dimension(c, (-X[0], 0.0), (X[0], 0.0), r"D_1", offset=-1.35)
    ph.dimension(c, (-X[1], 0.0), (X[1], 0.0), r"D_2", offset=-1.95)
    c.segment((-5.25, L), (-5.95, L), color="muted", width=style.CONSTR)
    ph.dimension(c, (-5.8, 0.0), (-5.8, L), "L", ext=False)

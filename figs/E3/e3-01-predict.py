"""E3, Chapter 1, fig:lit-predict. A square hole of 2 mm in a card, 2.0 m above the floor, in sunlight from above.

What shape and what size is the patch of light on the floor? (The answer, in sec:lit-rays: round, about
2.0 m x 9.30 mrad + 2 mm = 20.6 mm across, asserted.) The cone of light from the Sun's disc is drawn wider than it is.
"""

from _e3_01 import SUN_ANGLE
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

H, HOLE = 2.0, 2e-3
SPOT = H * SUN_ANGLE + HOLE
assert round(SPOT * 1e3, 1) == 20.6

ALT = ("A card lies flat, high above a floor, with a small square hole in the middle; an inset shows the hole, 2 "
       "millimetres on a side. Sunlight comes from straight above. Lines from the Sun pass through the hole and spread "
       "a little on the way down to the floor, 2.0 metres below, where a question mark marks the patch of light.")


@figure("e3-01-predict", size=(FULL * 0.8, 2.3), alt=ALT)
def predict(c):
    c.view(-3.2, 3.2, -0.45, 3.6)
    ph.ground(c, -2.4, 2.4, 0.0)
    c.segment((-2.0, 2.4), (-0.06, 2.4), width=1.6)
    c.segment((0.06, 2.4), (2.0, 2.4), width=1.6)
    for x in (-1.6, -0.8, 0.8, 1.6):
        c.arrow((x, 3.4), (x, 2.55), color="muted", width=style.CONSTR)
    c.text((0.0, 3.45), "sunlight", pos="above")
    c.region([(-0.06, 2.4), (0.06, 2.4), (0.34, 0.0), (-0.34, 0.0)], color="accent", k=0.6)
    c.segment((-0.34, 0.0), (0.34, 0.0), color="accent", width=2.0)
    c.text((0.0, 0.0), "?", pos="above")
    ph.dimension(c, (-1.2, 0.0), (-1.2, 2.4), r"2.0\ \mathrm{m}", offset=0.0)
    c.text((0.06, 2.4), "card", pos="above right")
    sq = [(2.2, 1.0), (2.8, 1.0), (2.8, 1.6), (2.2, 1.6)]
    c.polygon(sq, fill="white", color="ink", width=style.VECTOR)
    c.text((2.5, 1.0), "hole, 2 mm square", pos="below")
    c.segment((0.08, 2.36), (2.2, 1.6), color="muted", width=style.CONSTR, dash="dashed")

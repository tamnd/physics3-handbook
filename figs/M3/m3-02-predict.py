"""M3, Chapter 2, fig:lag-predict. The double pendulum of two equal rulers hanging at rest from a nail, and a finger
that pushes the lower end sideways with the force F (drawn in ink, the colour of a push in M1)."""

import _m3_02 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A nail under a ceiling. Two equal rulers hang straight down from it, one below the other, joined by a "
       "bolt. A push at the lower end to the right is shown by an arrow F.")


@figure("m3-02-predict", size=(0.55 * FULL, 2.6), alt=ALT)
def predict(c):
    c.view(-0.85, 1.05, -2.25, 0.3)
    ph.ceiling(c, -0.4, 0.4, 0.2)
    c.segment((0, 0.2), (0, 0.0), color="ink", width=ph.PART)
    o, b, e = k.rulers(c, 0.0, 0.0)
    c.text(b, "bolt", pos="right", gap=6)
    c.text(o, "nail", pos="right", gap=6)
    ph.force(c, e + (-0.6, 0.0), (0.52, 0.0), None, kind="push")
    c.label(e + (-0.34, 0.0), "F", pos="above", gap=3)

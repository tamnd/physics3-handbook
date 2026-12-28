"""B2, Chapter 2, fig:ebl-ex-orbit, the exercises. The orbit of the Earth with the Sun at one focus: nearest, 0.983 au,
in early January and farthest, 1.017 au, in early July. The ellipse is drawn far more eccentric than it is (e = 0.0167),
so that the two distances look different. A drawing, not to scale."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

A, E = 2.0, 0.6             # the drawn ellipse, not the true one
B = A * (1 - E * E) ** 0.5
F = A * E                   # the Sun sits at (F, 0) from the centre

ALT = ("A drawing of an elongated ellipse, the orbit of the Earth, with the Sun as a filled circle at one focus "
       "near the right end. A small circle on the ellipse at the right end, near the Sun, is labelled January, "
       "0.983 au. A small circle at the left end, far from the Sun, is labelled July, 1.017 au. Not to scale.")


@figure("b2-02-ex-orbit", size=(4.0, 2.0), aspect="equal", alt=ALT)
def ex_orbit(c):
    ph.ellipse(c, (0, 0), A, B, color="ink", width=0.8)
    c.circle((F, 0), 0.18, color="series2", fill="series2")
    c.text((F, -0.25), "Sun", pos="below")
    c.circle((A, 0), 0.09, color="series1", fill="series1")
    c.circle((-A, 0), 0.09, color="series1", fill="series1")
    c.text((A + 0.15, 0.12), "January", pos="right")
    c.text((A + 0.15, -0.2), "0.983 au", pos="right")
    c.text((-A - 0.15, 0.12), "July", pos="left")
    c.text((-A - 0.15, -0.2), "1.017 au", pos="left")

"""E1, Chapter 5, fig:cap-rolled. A rolled capacitor, end on. Two foils (accent and ink) wind as Archimedean
spirals r = r0 + p theta/(2 pi), the second half a turn of pitch behind the first, with two plastic films (grey)
between them. Out of the roll the four strips run flat to the right, where the brace marks the length l of the
strips. A wire leaves each foil."""

import math

import numpy as np

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

ALT = ("The end of a roll made of four long strips: two metal foils, one drawn in colour and one in black, with "
       "two grey plastic films between them. The strips wind round in a spiral, and their outer ends run out flat "
       "to the right as four parallel layers. A brace marks the length l of the strips. A wire is joined to each "
       "foil.")

R0, P, TURNS = 0.12, 0.28, 3.0
ROUT = R0 + P * TURNS            # the radius of the outer foil at the end of the roll
TAIL = 3.6                       # the end of the flat strips


def spiral(rend):
    """A spiral that grows by P each turn, wound anticlockwise, and ends at the bottom of the roll at the radius rend,
    where it runs to the right."""
    phi = np.linspace(-math.pi / 2 - 2 * math.pi * TURNS, -math.pi / 2, 500)
    r = rend - P * (-math.pi / 2 - phi) / (2 * math.pi)
    keep = r > 0.04
    return np.stack([r[keep] * np.cos(phi[keep]), r[keep] * np.sin(phi[keep])], axis=1)


@figure("e1-05-rolled", size=(WIDE, 1.9), alt=ALT)
def rolled(c):
    c.view(-1.3, 5.0, -1.6, 1.2)
    layers = [(0.0, "accent", 1.2, TAIL), (0.25, "muted", 0.6, TAIL - 0.2), (0.5, "ink", 1.2, TAIL),
              (0.75, "muted", 0.6, TAIL - 0.2)]
    for shift, col, w, end in layers:
        rend = ROUT - shift * P
        pts = spiral(rend)
        c.path(np.vstack([pts, [(end, -rend)]]), color=col, width=w)
    ya, yb = -ROUT, -(ROUT - 0.5 * P)
    ph.wire(c, [(TAIL, ya), (TAIL + 0.3, ya - 0.3), (TAIL + 0.9, ya - 0.3)])
    ph.wire(c, [(TAIL, yb), (TAIL + 0.3, yb + 0.3), (TAIL + 0.9, yb + 0.3)])
    c.brace((TAIL, ya - 0.12), (0.0, ya - 0.12), "l")
    c.text((1.9, 0.75), "metal foil", pos="right")
    c.segment((1.9, 0.68), (1.5, yb + 0.03), color="muted", width=0.5)
    c.text((1.9, 0.3), "plastic film", pos="right")
    c.segment((1.9, 0.24), (2.4, -(ROUT - 0.25 * P) + 0.03), color="muted", width=0.5)

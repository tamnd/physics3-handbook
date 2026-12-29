"""S15, Chapter 11, fig:moi-walker (01, the tightrope walker). A walker on a wire seen from the front, drawn to a
rough scale in metres: the wire end on at the origin, as the axis; a simple figure 1.8 m tall with its feet on the
wire; a pole _s15_11a.POLE_L = 10 m long held across the body at the hands, its ends drooping a little. A dimension
line over the pole marks its length. A short curved arrow in the accent round the wire, over the head, marks the
start of a tip to the right.
"""

import numpy as np
from _s15_10a import axis_mark
from _s15_11a import POLE_L

from phb.figlib import figure, style
from phb.figlib import physics as ph

HALF = POLE_L / 2
Y_HAND = 1.15
DROOP = 0.3
Y_DIM = 2.35

ALT = ("A person seen from the front stands on a wire, which is seen end on as a small circle with a dot under the "
       "feet, labelled wire (axis). The person holds a long straight pole across the body at the hands; the pole is "
       "more than five times as long as the person is tall, and its ends droop a little. A dimension line over the "
       "pole marks 10 m. A short curved arrow in colour, centred on the wire, passes over the head and points to "
       "the right, labelled tip.")


def pole_y(x):
    return Y_HAND - DROOP * (x / HALF) ** 2


@figure("s15-11-walker", size=(3.7, 1.45), alt=ALT)
def walker(c):
    x = np.linspace(-HALF, HALF, 81)
    c.path(np.stack([x, pole_y(x)], axis=1), color="ink", width=1.6, smooth=True)
    # the walker: legs, body, arms and head
    for s in (-1, 1):
        c.segment((0.02 * s, 0.04), (0.11 * s, 0.88), color="ink", width=1.6)
        c.path([(0.17 * s, 1.40), (0.32 * s, 1.24), (0.36 * s, pole_y(0.36))], color="ink", width=1.4)
    c.rounded_rect(-0.19, 0.86, 0.19, 1.46, 0.07, color="ink", width=style.VECTOR, fill="light")
    c.circle((0.0, 1.63), 0.14, color="ink", width=style.VECTOR, fill="white")
    axis_mark(c, (0.0, 0.0), 0.06)
    c.text((0.0, -0.06), "wire (axis)", pos="below")
    c.text((HALF - 0.4, pole_y(HALF - 0.4) - 0.05), "pole", pos="below")
    c.arc((0.0, 0.0), 2.0, 78, 96, arrow="<-", color="accent", width=style.VECTOR)
    c.text((-0.25, 2.0), "tip", pos="left", color="accent")
    ph.dimension(c, (-HALF, Y_DIM), (HALF, Y_DIM), rf"{POLE_L:.0f}\ \mathrm{{m}}")
    for s in (-1, 1):
        c.helper((s * HALF, pole_y(HALF) + 0.08), (s * HALF, Y_DIM + 0.05))

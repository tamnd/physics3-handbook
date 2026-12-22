"""B1, Chapter 4, fig:bdy-cyclist-flow. The flow of power through a cyclist who gives 200 W to the pedals at an
efficiency of 0.24, as a band diagram (a Sankey diagram): the width of each band is proportional to its power. The
food power of 833 W splits into 200 W of work and 633 W of heat. The efficiency 0.24 is the value derived in Section 3
from the Compendium entry 01236 (10.8 MET at 200 to 229 W) for a model rider of 70 kg."""

import numpy as np

from phb.figlib import figure

W, ETA = 200.0, 0.24
P_IN = W / ETA
Q = P_IN - W
assert (round(P_IN), round(Q)) == (833, 633)
S = 1.4 / P_IN   # drawing units per watt

ALT = ("A band diagram. A wide band labelled food, 833 W, enters from the left. It splits in two: a narrow dark band "
       "of about one quarter of the width goes straight on to the right and is labelled work on the pedals, 200 W; a wide "
       "light band of about three quarters of the width bends down and is labelled heat, 633 W.")


def bend(x0, y0, x1, y1, n=30):
    """A smooth step from (x0, y0) to (x1, y1)."""
    s = np.linspace(0, 1, n)
    return [(x0 + (x1 - x0) * t, y0 + (y1 - y0) * (3 * t * t - 2 * t ** 3)) for t in s]


@figure("b1-04-cyclist-flow", size=(4.4, 2.2), alt=ALT)
def flow(c):
    top, wb, qb = 1.4, W * S, Q * S
    bot = top - P_IN * S
    c.path([(0, bot), (1.2, bot), (1.2, top), (0, top)], color="accent", width=0.5, closed=True,
           fill="accent!45")
    c.path([(1.2, top - wb), (3.6, top - wb), (3.6, top), (1.2, top)], color="accent", width=0.5, closed=True,
           fill="accent!85")
    upper = bend(1.2, top - wb, 2.6, top - wb - 0.6)
    lower = bend(1.2, bot, 2.6, bot - 0.6)
    pts = upper + [(3.6, top - wb - 0.6), (3.6, bot - 0.6)] + lower[::-1]
    c.path(pts, color="accent", width=0.5, closed=True, fill="accent!15")
    c.label((0.6, (top + bot) / 2), r"\text{food}\ 833\ \mathrm{W}", pos="center")
    c.label((3.6, top - wb / 2), r"\text{work on the pedals}\ 200\ \mathrm{W}", pos="right")
    c.label((3.6, bot - 0.6 + qb / 2), r"\text{heat}\ 633\ \mathrm{W}", pos="right")

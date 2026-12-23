"""T1, Chapter 7, fig:sdl-opening. A cup of tea filmed as it cools, and the same film run backward.

The tea cools from 80 °C towards a room at 20 °C by Newton's law, with the time constant that takes it to 38 °C in
30 min: T - 20 = 60 exp(-t/tau), 60 exp(-30/tau) = 18, so tau = 30/ln(60/18) = 24.9 min. At 15 min it is at
20 + 60 (18/60)^(1/2) = 52.9 °C, printed as 53 °C. (a) The film forward: the cups at 0, 15 and 30 min, with steam
that rises and thins. (b) The film backward: the same cups in the other order, with the steam drawn sinking into
the cup. Energy is conserved in both. Asserted: the three temperatures.
"""

import math

from _t1_06 import vessel

from phb.figlib import FULL, figure, style, tint

TAU = 30 / math.log(60 / 18)
T = [20 + 60 * math.exp(-t / TAU) for t in (0, 15, 30)]
assert round(TAU, 1) == 24.9 and [round(x) for x in T] == [80, 53, 38]

ALT = ("Two rows of three mugs of tea. (a) The film forward. At 0 minutes the tea is at 80 degrees Celsius and a lot "
       "of steam rises from it; at 15 minutes it is at 53 degrees with less steam; at 30 minutes at 38 degrees with "
       "a faint wisp. Arrows on the steam point up. (b) The film backward. The mugs come in the other order, from 38 "
       "to 53 to 80 degrees, and arrows on the steam point down into the mug. The room is at 20 degrees.")

FILL = [tint("series5", 0.6), tint("series5", 0.75), tint("series5", 0.88)]


def steam(c, x, y, n, down):
    """n wisps of steam above a mug at x whose water is at y, with an arrowhead up or down."""
    for k in range(n):
        u = x + (k - (n - 1) / 2) * 0.28
        pts = [(u, y + 0.12), (u + 0.08, y + 0.3), (u - 0.06, y + 0.48), (u + 0.04, y + 0.66)]
        c.path(pts, color="muted", width=style.VECTOR, smooth=True, arrow="<-" if down else "->")


@figure("t1-07-opening", size=(FULL, 1.75), panels=2, alt=ALT)
def opening(a, b):
    for c, order, down in ((a, (0, 1, 2), False), (b, (2, 1, 0), True)):
        for i, k in enumerate(order):
            x = 1.75 * i
            level = vessel(c, x, 0.0, "mug", FILL[k])
            steam(c, x, level, 3 - k, down)
            c.label((x, -0.5), f"{round(T[k])}" + r"\,^\circ\mathrm{C}", pos="center", halo=True)
            c.label((x, -0.95), f"{15 * i}" + r"\,\mathrm{min}", pos="below", gap=3)
        c.path([(-0.8, -0.95), (4.4, -0.95)], color="ink", width=style.CURVE)
    a.caption = "the film forward"
    b.caption = "the film backward"

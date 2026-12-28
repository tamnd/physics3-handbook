"""R1, Chapter 6, fig:twn-length. Three world lines from the departure to the meeting, on the diagram of the Earth in
years and light years.

All three go from the origin to the meeting (0, 10). The straight line rests at x = 0 and has the proper time 10
years. The line that turns at (4, 5), at 0.8c, has 2 sqrt(25 - 16) = 6 years. The line that turns at (4.95, 5), at
0.99c, has 10 sqrt(1 - 0.99^2) = 1.41 years. On the paper they are 10, 12.81 and 14.07 long.
"""

import math

from _r1_05 import axes_st, ticks_st
from _r1_06 import CT_MEET, CT_TURN

from phb.figlib import figure, style

TOP = CT_MEET + 0.6
LINES = ((4.0, "accent", "6"), (4.95, "ink", "1.41"))
for x, _, s in LINES:
    assert f"{2 * math.sqrt(CT_TURN ** 2 - x * x):.3g}" == s
assert round(2 * math.hypot(4.0, 5.0), 2) == 12.81 and round(2 * math.hypot(4.95, 5.0), 2) == 14.07

ALT = ("A spacetime diagram of the Earth, with x across from 0 to 5 light years and c t up from 0 to 10 years. Three "
       "world lines join the origin to the meeting at 10 years on the time axis. The first runs straight up the "
       "time axis and is labelled tau equals 10 years. The second leans out to x equal to 4 at 5 years and back, and "
       "is labelled 6 years. The third leans out further, nearly at 45 degrees, to x equal to 4.95 at 5 years and "
       "back, and is labelled 1.41 years.")


@figure("r1-06-length", size=(3.0, 3.6), alt=ALT)
def length(c):
    c.view(-2.6, 8.4, -1.2, TOP + 1.0)
    axes_st(c, -0.4, 5.6, -0.4, TOP, xname="", yname="")
    c.text((5.85, 0.0), "$x$ (light years)", pos="right", gap=3)
    c.text((0.0, TOP + 0.25), "$ct$ (years)", pos="right", gap=4)
    ticks_st(c, xs=(1, 2, 3, 4, 5), ys=(2, 4, 6, 8, 10))
    c.path([(0.0, 0.0), (0.0, CT_MEET)], color="ink", width=style.VECTOR)
    for x, col, _ in LINES:
        c.path([(0.0, 0.0), (x, CT_TURN), (0.0, CT_MEET)], color=col, width=style.VECTOR,
               dash="dashed" if col == "ink" else None)
    c.point((0.0, 0.0), color="ink", r=2.2)
    c.point((0.0, CT_MEET), color="ink", r=2.2)
    c.label((0.0, 7.0), r"\tau = 10", pos="left", gap=4)
    c.label((3.2, 4.0), r"\tau = 6", pos="above left", color="accent", gap=3)
    c.label((4.95, CT_TURN), r"\tau = 1.41", pos="right", gap=4)

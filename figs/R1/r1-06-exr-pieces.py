"""R1, Chapter 6, fig:twn-exr-pieces and exr:twn-pieces. A world line of three straight pieces on the diagram of S, in
years and light years.

The pieces join (0, 0), (2, 4), (2, 6) and (0, 9): 0.5c out for 4 years, at rest for 2 years, 0.667c back for 3 years.
Their proper times are sqrt(12) = 3.46, 2 and sqrt(5) = 2.24 years, 7.70 in all, against 9 for the straight world line
that runs up the time axis.
"""

import math

from _r1_05 import axes_st, ticks_st

from phb.figlib import figure, style

PTS = ((0.0, 0.0), (2.0, 4.0), (2.0, 6.0), (0.0, 9.0))
TAUS = [math.sqrt((q[1] - p[1]) ** 2 - (q[0] - p[0]) ** 2) for p, q in zip(PTS, PTS[1:])]
assert [f"{t:.2f}" for t in TAUS] == ["3.46", "2.00", "2.24"] and f"{sum(TAUS):.2f}" == "7.70"
TOP = 9.6

ALT = ("A spacetime diagram of S, with x across from 0 to 3 light years and c t up from 0 to 9 years. A world line of "
       "three straight pieces leaves the origin, leans to the right up to the event 2, 4, runs straight up to the "
       "event 2, 6, and leans back to the left to the event 0, 9 on the time axis. The corners are marked with dots "
       "and their coordinates.")


@figure("r1-06-exr-pieces", size=(2.8, 3.4), alt=ALT)
def exr_pieces(c):
    c.view(-1.4, 7.0, -1.2, TOP + 1.0)
    axes_st(c, -0.4, 3.0, -0.4, TOP, xname="", yname="")
    c.text((3.25, 0.0), "$x$ (light years)", pos="right", gap=3)
    c.text((0.0, TOP + 0.25), "$ct$ (years)", pos="right", gap=4)
    ticks_st(c, xs=(1, 2, 3), ys=(1, 2, 3, 4, 5, 6, 7, 8, 9))
    c.path(list(PTS), color="accent", width=style.VECTOR)
    for p in PTS[1:]:
        c.point(p, color="accent", r=2.2)
    c.label(PTS[1], "(2, 4)", pos="right", color="accent", gap=4)
    c.label(PTS[2], "(2, 6)", pos="right", color="accent", gap=4)
    c.label(PTS[3], "(0, 9)", pos="above right", color="accent", gap=3)

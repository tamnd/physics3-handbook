"""F3, Chapter 7, fig:lsi-wire-loops. The field of a wire, with one loop round the wire and one beside it.

The field F = (-y, x)/(x^2 + y^2) of a wire along z through the origin (the dot), as arrows of length 0.25 |F| cut at
0.35. Its curl test dF_y/dx - dF_x/dy is 0 at every point but the origin. (a) The loop C_1, the circle of radius 1
round the wire, and the loop C_2, the circle of radius 0.7 round (2.2, 0.5) beside it, both anticlockwise. (b) The
running integral of F . dl against the angle t round each loop: on C_1 it grows at the rate 1 to 2 pi, on C_2 it goes up
and down and ends at 0 (asserted with _f3_07).
"""

import math

import numpy as np
from _f3_05 import arrow_grid, line_with_arrow
from _f3_07 import circle_path, line_integral, wire

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LOOPS = {"C_1": ((0.0, 0.0), 1.0), "C_2": ((2.2, 0.5), 0.7)}
TS = np.linspace(0, 2 * math.pi, 181)
RUN = {k: np.array([line_integral(wire, *circle_path(c, r), 0, t, pieces=4) for t in TS]) for k, (c, r) in LOOPS.items()}
assert abs(RUN["C_1"][-1] - 2 * math.pi) < 1e-10 and abs(RUN["C_2"][-1]) < 1e-8
assert np.allclose(RUN["C_1"], TS, atol=1e-10)
h = 1e-5
for x, y in ((0.7, -0.4), (2.0, 1.1), (-1.3, 0.2)):
    curl = ((wire(x + h, y)[1] - wire(x - h, y)[1]) - (wire(x, y + h)[0] - wire(x, y - h)[0])) / (2 * h)
    assert abs(curl) < 1e-6

ALT = ("(a) Arrows that go round a dot at the centre anticlockwise, long next to the dot and short far from it. A "
       "circle C1 goes round the dot. A smaller circle C2 sits to the right of it and does not go round the dot. "
       "(b) A graph of the work so far against the angle round each loop. For C1 it is a straight line from 0 up to "
       "2 pi. For C2 it rises, falls below zero and comes back to 0.")


@figure("f3-07-wire-loops", size=(FULL, 2.4), panels=2, ratios=(1.15, 1.0), share=False, alt=ALT)
def wire_loops(a, b):
    a.view(-1.6, 3.1, -1.5, 1.6)
    g = np.arange(-1.4, 3.01, 0.44)
    arrow_grid(a, wire, g, np.arange(-1.3, 1.5, 0.44), scale=0.25, cap=0.35, least=0.05, color="muted",
               skip=lambda x, y: math.hypot(x, y) < 0.35)
    for k, (c, r) in LOOPS.items():
        pts = np.array([circle_path(c, r)[0](t) for t in TS])
        line_with_arrow(a, pts, color="accent", width=style.CURVE, at=0.12, head=0.09)
        a.label(circle_path(c, r)[0](-0.9), k, pos="below right", color="accent", gap=2, halo=True)
    a.point((0, 0), color="ink", r=2.4)
    a.caption = "two loops"

    f = ph.Frame(b, (0, 2 * math.pi), (-1.2, 6.8), box=(0, 0, 2.5, 2.0))
    f.axes("t", "", xticks=[0, math.pi, 2 * math.pi], xticklabels=["0", r"\pi", r"2\pi"], yticks=[0, 2, 4, 6])
    for k, dash in (("C_1", "solid"), ("C_2", "dashed")):
        f.curve((TS, RUN[k]), color="accent" if k == "C_1" else "ink", width=style.CURVE, dash=dash)
    b.label(f(4.2, 4.2), r"C_1", pos="above left", color="accent")
    b.label(f(4.6, 0.0), r"C_2", pos="below", gap=4)
    b.caption = "the work so far"

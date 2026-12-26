"""F4, Chapter 10, fig:bsl-angle. Why the order n must be whole on a disc.

(a) cos(n phi) for phi from 0 to 2 pi, n = 2 (accent) and n = 1.5 (dashed ink): n = 2 ends at 1 where it started;
n = 1.5 ends at cos(3 pi) = -1 (asserted), marked with a hollow dot against the full dot of the start. (b) The sign
of cos(2 phi) on the unit disc: the four slices centred on phi = 0, 90, 180, 270 degrees, up (tint of accent) and down
(grey) in turn, and the two nodal lines at 45 and 135 degrees, from patches(2, 1) and nodal_lines(2, 1) of _f4_10.
"""

import math

import numpy as np
from _f4_10 import nodal_lines, patches

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

PH = np.linspace(0, 2 * math.pi, 400)
assert abs(math.cos(1.5 * 2 * math.pi) + 1) < 1e-12
UP, DOWN = tint("accent", 0.45), tint("ink", 0.7)

ALT = ("(a) Two curves against the angle from 0 to 2 pi. The highlighted cos 2 phi swings twice and ends at 1, where "
       "it began. The dashed cos 1.5 phi swings one and a half times and ends at -1, an open dot, far from the "
       "start at 1. (b) A disc cut by two crossing diameters into four slices, highlighted to the right and left, "
       "grey above and below.")


@figure("f4-10-angle", size=(FULL, 1.9), panels=2, share=False, ratios=(1.5, 1), alt=ALT)
def angle(a, b):
    f = ph.Frame(a, (0, 2 * math.pi), (-1.25, 1.25), box=(0, 0, 3.0, 1.6))
    f.axes("\\varphi", "", "", "", xticks=[0, math.pi, 2 * math.pi], xticklabels=["0", "\\pi", "2\\pi"],
           yticks=[-1, 0, 1], grid=False, xat=-1.25)
    a.path([f(0, 0), f(2 * math.pi, 0)], color="light", width=style.GRID)
    f.curve((PH, np.cos(2 * PH)), color="accent")
    f.curve((PH, np.cos(1.5 * PH)), color="ink", width=style.VECTOR, dash="dashed")
    f.point(0, 1, color="ink", r=1.8)
    f.point(2 * math.pi, 1, color="accent", r=1.8)
    f.point(2 * math.pi, -1, color="ink", hollow=True, r=2.0)
    a.label(f(math.pi / 2, -1), "\\cos 2\\varphi", pos="below", size="small", gap=2, color="accent")
    a.label(f(4 * math.pi / 3, 0.75), "\\cos 1.5\\varphi", pos="right", size="small", gap=3)
    a.caption = "once round the centre"

    for sign, poly in patches(2, 1):
        shade = UP if sign > 0 else DOWN
        b.path(poly, color=shade, width=style.CONSTR, closed=True, fill=shade, layer=1)
    for line in nodal_lines(2, 1):
        b.path(line, color="ink", width=style.CTRL)
    b.circle((0, 0), 1.0, color="ink", width=style.VECTOR)
    b.caption = "the sign of $\\cos 2\\varphi$"

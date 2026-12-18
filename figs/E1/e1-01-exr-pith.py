"""E1, Chapter 1, fig:chg-exr-pith. Two charged pith balls hang from one point on threads of 0.30 m, each 10 degrees
from the vertical (to scale). No forces are drawn: the problem asks for the free-body diagram.
"""

import math

from phb.figlib import figure, style, tint

L, TH = 0.30, math.radians(10)
S = 10.0
assert abs(2 * L * math.sin(TH) - 0.1042) < 1e-4    # the balls are about 10 cm apart

ALT = "Two small balls hang from one point on threads of length 0.30 m. Each thread makes an angle of 10 degrees with the vertical."


@figure("e1-01-exr-pith", size=(2.6, 2.4), alt=ALT)
def exr_pith(c):
    c.segment((-1.0, 0), (1.0, 0), color="ink", width=style.CURVE)
    for i in range(8):
        x = -0.95 + i * 0.25
        c.segment((x, 0), (x + 0.16, 0.16), color="muted", width=style.CONSTR)
    c.segment((0, 0), (0, -L * S - 0.2), color="muted", width=style.CONSTR, dash="dashed")
    ends = [(s * L * S * math.sin(TH), -L * S * math.cos(TH)) for s in (-1, 1)]
    for e in ends:
        c.segment((0, 0), e, color="ink", width=style.CTRL)
        c.circle(e, 0.14, color="ink", width=style.CTRL, fill=tint("series2", 0.6))
    c.angle((0, 0), ends[0], (0, -1), r=36)
    c.angle((0, 0), (0, -1), ends[1], r=36)
    # the two labels go outside the threads: at the bisectors they would run into each other
    for e, pos in zip(ends, ("left", "right")):
        c.label((0.8 * e[0] / (L * S), 0.8 * e[1] / (L * S)), "10^\\circ", pos=pos, size="footnotesize", gap=4)
    c.label((ends[1][0] / 2, ends[1][1] / 2), "0.30\\ \\mathrm{m}", pos="right", size="footnotesize", gap=4)

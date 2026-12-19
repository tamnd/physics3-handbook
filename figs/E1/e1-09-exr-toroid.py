"""E1, Chapter 9, fig:mmt-exr-toroid (exr:mmt-toroid). An iron ring of mean radius r = 5.0 cm with a coil wound evenly
round all of it, carrying the current I; the dashed circle of radius r is the path of Ampere's law for H. Only some
of the 300 turns are drawn (24), and the drawing is not to scale."""

import math

import numpy as np

from phb.figlib import MAIN, figure, style, tint

ALT = ("An iron ring seen from above, with a coil of wire wound evenly round all of it and two leads that carry "
       "the current I. A dashed circle of radius r runs round the middle of the ring.")

R0, R1, NT = 0.8, 1.2, 24


@figure("e1-09-exr-toroid", size=(MAIN, 2.2), alt=ALT)
def toroid(c):
    c.view(-1.8, 1.8, -1.45, 1.45)
    t = np.linspace(0, 2 * math.pi, 200)
    outer = [(R1 * math.cos(x), R1 * math.sin(x)) for x in t]
    inner = [(R0 * math.cos(x), R0 * math.sin(x)) for x in t[::-1]]
    c.polygon(outer + inner, fill=tint("muted", 0.8), color="ink", width=style.CTRL)
    for k in range(NT):
        x = 2 * math.pi * (k + 0.5) / NT
        c.segment(((R0 - 0.06) * math.cos(x), (R0 - 0.06) * math.sin(x)),
                  ((R1 + 0.06) * math.cos(x), (R1 + 0.06) * math.sin(x)), color="ink", width=style.VECTOR)
    x = 2 * math.pi * 0.5 / NT
    p = ((R1 + 0.06) * math.cos(x), (R1 + 0.06) * math.sin(x))
    c.arrow(p, (p[0] + 0.45, p[1] + 0.05), color="ink", width=style.CTRL)
    c.label((p[0] + 0.45, p[1] + 0.05), "I", pos="right")
    rm = 0.5 * (R0 + R1)
    c.path([(rm * math.cos(x), rm * math.sin(x)) for x in t], color="accent", width=style.CTRL, dash="dashed")
    c.segment((0, 0), (rm * math.cos(2.4), rm * math.sin(2.4)), color="ink", width=style.GRID)
    c.point((0, 0), r=1.4)
    c.label((0.5 * rm * math.cos(2.4), 0.5 * rm * math.sin(2.4)), "r", pos="above right")

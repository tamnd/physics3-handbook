"""M2, Chapter 8, fig:stw-pluck-terms. A string plucked at its middle, h = 5.0 mm, L = 1. (a) The modes 1, 3, 5, 7,
b_n sin(n pi x) with b_n = 8h sin(n pi/2)/(n pi)^2 = 4.05, -0.450, 0.162, -0.083 mm. (b) Their sum (accent) on the
triangle (grey dashed)."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_08 import pluck, pluck_b

H = 5.0

ALT = ("Left: four sine curves for the modes 1, 3, 5 and 7 of a string plucked at its middle. The first is a single "
       "arch about 4 millimetres high; the others have three, five and seven loops and are much smaller, below half a "
       "millimetre. Right: their sum lies close to the triangle of the pluck, rounded at the peak and a little wavy "
       "along the sides.")


@figure("m2-08-pluck-terms", size=(FULL, 2.4), panels=2, cols=2, alt=ALT)
def pluck_terms(a, b):
    cs = (a, b)
    xs = np.linspace(0, 1, 401)
    bn = {n: float(pluck_b(n, 0.5, H)) for n in (1, 3, 5, 7)}
    assert [round(bn[1], 2), round(bn[3], 3), round(bn[5], 3)] == [4.05, -0.450, 0.162]
    for c in (a, b):
        fr = ph.Frame(c, (0, 1), (-1, 5.5), box=(0, 0, 4, 2.6))
        fr.axes("x", "y", "", "mm", xticks=[0, 0.5, 1], xticklabels=["0", "L/2", "L"], yticks=[0, 1, 2, 3, 4, 5],
                xat=0)
        c.frame = fr
    fa = a.frame
    for n, col in ((1, "ink"), (3, "accent"), (5, "ink"), (7, "accent")):
        fa.curve((xs, bn[n] * np.sin(n * np.pi * xs)), color=col if n > 1 else "ink",
                 width=style.CURVE if n == 1 else style.VECTOR, dash="solid" if n in (1, 3) else "dashed")
    a.label(fa(0.5, bn[1]), f"n = 1", pos="above")
    a.label(fa(0.5, 0.45), "n = 3", pos="above", size="small", color="accent")
    a.caption = "the modes 1, 3, 5 and 7"
    fb = b.frame
    fb.curve((xs, pluck(xs, 0.5, H)), color="muted", width=style.VECTOR, dash="dashed")
    s = sum(bn[n] * np.sin(n * np.pi * xs) for n in bn)
    fb.curve((xs, s), color="accent", width=style.CURVE)
    assert abs(np.interp(0.5, xs, s) - 4.748) < 0.001
    b.caption = "their sum on the pluck"

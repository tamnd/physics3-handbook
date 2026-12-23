"""F4, Chapter 7, fig:sep-tent-sum. The tent of ex:sep-tent built from its odd sine modes.

The aluminium rod, L = 30 cm, u0 = 60 K, b_n = 8 u0 sin(n pi/2)/(n^2 pi^2): b1 = 48.634, b3 = -5.4038, b5 = 1.9454 K
(asserted in _f4_07). (a) The three modes with their weights. (b) The tent (dashed) and the sums of one, two and
three odd modes, which reach 48.634, 54.038 and 55.983 C at the middle (asserted).
"""

import math

import numpy as np
from _f4_07 import B_TENT, tent0

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.linspace(0, 0.30, 1201)
XC = 100 * X
TERMS = [B_TENT[n - 1] * np.sin(n * math.pi * X / 0.30) for n in (1, 3, 5)]
SUMS = [sum(TERMS[:k]) for k in (1, 2, 3)]
assert [round(float(s[600]), 3) for s in SUMS] == [48.634, 54.038, 55.983]

ALT = ("(a) Three sine curves along a rod 30 centimetres long: a broad arch 48.6 kelvin high (highlighted), a curve of "
       "three half-waves dipping to minus 5.4 kelvin at the middle, and a small curve of five half-waves 1.95 kelvin "
       "high. (b) A dashed tent rising from zero at the ends to 60 degrees at the middle, with three smooth curves "
       "below its peak; each added mode brings the curve closer to the tent, but all fall short at the sharp corner.")


@figure("f4-07-tent-sum", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def tent_sum(a, b):
    f = ph.Frame(a, (0, 30), (-10, 55), box=(0, 0, 2.0, 1.45))
    f.axes("x", "T", "cm", "K", xticks=[0, 10, 20, 30], yticks=[0, 20, 40], grid=False)
    a.path([f(0, 0), f(30, 0)], color="muted", width=style.CTRL)
    for k, y in enumerate(TERMS):
        f.curve((XC, y), color="accent" if k == 0 else "ink", width=style.CURVE if k == 0 else style.VECTOR)
    a.label(f(15, 48.634), "n = 1", pos="above", size="small", color="accent", gap=2)
    a.label(f(15, 5.4038), "n = 3", pos="above", size="small", gap=2)
    a.label(f(25.5, 1.9454 * math.sin(5 * math.pi * 25.5 / 30)), "n = 5", pos="above", size="small", gap=3)
    a.caption = "three modes"

    g = ph.Frame(b, (0, 30), (0, 65), box=(0, 0, 2.0, 1.45))
    g.axes("x", "T", "cm", "^\\circ C", xticks=[0, 10, 20, 30], yticks=[0, 20, 40, 60], grid=False)
    g.curve((XC, tent0(X)), color="ink", width=style.VECTOR, dash="dashed")
    for k, y in enumerate(SUMS):
        g.curve((XC, y), color="accent" if k == 2 else "ink", width=style.CURVE if k == 2 else style.VECTOR)
    b.caption = "the sums"

"""F4, Chapter 5, fig:lpl-predict. Three pairs of poles and three step responses, to be matched.

(a) The s plane in units of 1000 1/s with three pairs of poles (ink crosses), all at the distance sqrt(10) from 0, so
omega_0 = 3162.28 rad/s for each: A at -1 +- 3i, B at -3 +- 1i and C at -0.25 +- sqrt(9.9375) i = -0.25 +- 3.1524i
(asserted). (b) Their step responses step2(t, sig, om) of _f4_05 with the gain 1, over 8 ms, in a shuffled order:
curve 1 (solid) is C, curve 2 (dashed) is B and curve 3 (dotted) is A. The peaks are 1.7795 for C, 1.0000 for B
(B overshoots by e^(-3 pi) = 8.1e-5) and 1.3509 for A (asserted).
"""

import math

import numpy as np
from _f4_05 import cross, splane, step2

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PAIRS = {"A": (-1.0, 3.0), "B": (-3.0, 1.0), "C": (-0.25, math.sqrt(10 - 0.0625))}
assert round(PAIRS["C"][1], 4) == 3.1524
for s, w in PAIRS.values():
    assert abs(s * s + w * w - 10) < 1e-12
T = np.linspace(0, 8, 1601)                       # ms; the rates are in 1/ms
Y = {k: step2(T, s, w) for k, (s, w) in PAIRS.items()}
assert round(float(Y["C"].max()), 4) == 1.7795 and round(float(Y["A"].max()), 4) == 1.3509
assert round(float(Y["B"].max()), 4) == 1.0001 or round(float(Y["B"].max()), 4) == 1.0000
CURVES = [("1", "C", "solid"), ("2", "B", "dashed"), ("3", "A", "dotted")]

ALT = ("(a) A plane with the axes Re s and Im s and three pairs of crosses, mirror images across the real axis: A at "
       "minus 1 and height 3, B at minus 3 and height 1, C close to the vertical axis at height about 3. (b) Three "
       "curves against time from 0 to 8 milliseconds that all settle at 1. Curve 1, solid, overshoots to about 1.8 "
       "and rings for the whole time. Curve 2, dashed, rises smoothly to 1 within about 2 milliseconds. Curve 3, "
       "dotted, overshoots to about 1.35 and settles after one or two swings. A key at the "
       "top pairs each number with its line style.")


@figure("f4-05-predict", size=(FULL, 2.0), panels=2, ratios=(0.8, 1.4), share=False, alt=ALT)
def predict(a, b):
    a.view(-4.0, 2.3, -4.4, 4.6)
    splane(a, -3.8, 0.8, -3.6, 3.6, xticks=[-3, -2, -1], yticks=[-3, -1, 1, 3], xticklabels=["", "-2", ""], zero="",
           yside="right")
    for name, (s, w) in PAIRS.items():
        for y in (w, -w):
            cross(a, (s, y), 0.17, color="ink")
        a.label((s, -w), name, pos="below", gap=6)
    a.caption = "three pairs of poles"

    f = ph.Frame(b, (0, 8), (0, 2), box=(0, 0, 2.8, 1.6))
    f.axes("t", "y", "ms", "", xticks=[0, 2, 4, 6, 8], yticks=[0, 1, 2], grid=False)
    b.path([f(0, 1), f(8, 1)], color="light", width=style.GRID)
    for i, (num, k, dash) in enumerate(CURVES):
        f.curve((T, Y[k]), color="ink", width=style.CURVE, dash=dash)
        x = 3.0 + 1.8 * i                          # a key in the free band above the curves
        b.label(f(x, 1.9), num, pos="center", size="small")
        b.path([f(x + 0.3, 1.9), f(x + 1.2, 1.9)], color="ink", width=style.CURVE, dash=dash)
    b.caption = "three step responses"

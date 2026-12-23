"""F4, Chapter 7, fig:sep-cosine. The cosine modes of a rod with both ends insulated, and a rod that evens out.

(a) cos(n pi x/L) for n = 0 to 3 on x in cm, L = 30 cm. (b) even(x, t) of _f4_07: the left half at 60 C and the right
half at 20 C (dashed), and the profile after 5, 30 (accent) and 120 s, from 399 cosine modes with tau1 = 93.145 s. The
mean stays 40 C (asserted), and the ends come within 1 K of it after 301.5 s.
"""

import math

import numpy as np
from _f4_07 import A_EVEN, L_AL, TAU1, even

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.linspace(0, L_AL, 1201)
XC = 100 * X
PROF = {t: even(X, t) for t in (5, 30, 120)}
for y in PROF.values():
    assert abs(float(np.sum((y[1:] + y[:-1]) / 2) / (len(X) - 1)) - 40) < 1e-6
assert round(TAU1 * math.log(A_EVEN[0]), 1) == 301.5
assert abs(float(even(0.0, 301.54)) - 41.0) < 0.01

ALT = ("(a) Four cosine shapes along a rod 30 centimetres long, each flat at both ends: a constant, a half-wave "
       "falling from 1 to minus 1 (highlighted), a full wave and one and a half waves. (b) Temperature along the rod. "
       "The dashed start is 60 degrees on the left half and 20 degrees on the right half. After 5 seconds the step is "
       "rounded, after 30 seconds (highlighted) it is a gentle slope from about 54 to 26 degrees, and after 120 "
       "seconds a flatter slope about 40 degrees. Every profile is flat at the ends.")


@figure("f4-07-cosine", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def cosine(a, b):
    f = ph.Frame(a, (0, 30), (-1.15, 1.25), box=(0, 0, 2.0, 1.45))
    f.axes("x", "X_n", "cm", "", xticks=[0, 10, 20, 30], yticks=[-1, 0, 1], grid=False)
    a.path([f(0, 0), f(30, 0)], color="muted", width=style.CTRL)
    for n in (3, 2, 0, 1):
        f.curve((XC, np.cos(n * math.pi * X / L_AL)), color="accent" if n == 1 else "ink",
                width=style.CURVE if n == 1 else style.VECTOR)
    a.label(f(30, 1.0), "n = 0", pos="above left", size="small", gap=2)
    a.label(f(8, math.cos(math.pi * 8 / 30)), "n = 1", pos="above right", size="small", color="accent", gap=2)
    a.caption = "the shapes"

    g = ph.Frame(b, (0, 30), (15, 65), box=(0, 0, 2.0, 1.45))
    g.axes("x", "T", "cm", "^\\circ C", xticks=[0, 10, 20, 30], yticks=[20, 40, 60], grid=False)
    g.curve(([0, 15, 15, 30], [60, 60, 20, 20]), color="ink", width=style.VECTOR, dash="dashed")
    for t in (5, 30, 120):
        g.curve((XC, PROF[t]), color="accent" if t == 30 else "ink", width=style.CURVE if t == 30 else style.VECTOR)
    b.label(g(25, float(PROF[120][1000])), "120\\,\\mathrm{s}", pos="below", size="small", gap=3)
    b.caption = "evening out"

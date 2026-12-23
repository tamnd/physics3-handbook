"""F4, Chapter 8, fig:stl-weight. The weighted orthogonality of the first two modes of the string of two densities.

knot(n, x) of _f4_08, with sin(k1 x) on the light half and C sin(k2 (L - x)) on the heavy half, C1 = sqrt3/2 and
C2 = -sqrt3/2 (asserted). (a) Mode 1 (accent) and mode 2 (dashed); the heavy half shaded. (b) mu X1 X2 in g/m
(accent, the areas under it shaded): 0.19148 g on the light half and -0.19148 g on the heavy half (asserted), and
X1 X2 times 1 g/m (dashed), whose total is 0.14361 g (asserted).
"""

import math

import numpy as np
from _f4_08 import A_KN, L_KN, THETA, knot

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.concatenate([np.linspace(0, A_KN, 1001), np.linspace(A_KN, L_KN, 1001)])
X1, X2 = knot(1, X), knot(2, X)
LIGHT = np.arange(X.size) < 1001
MU = np.where(LIGHT, 1.0, 4.0)
PROD = MU * X1 * X2
assert abs(float(knot(1, 0.75)) / math.sin(THETA[0]) - math.sqrt(3) / 2) < 1e-12
assert abs(float(knot(2, 0.75)) / math.sin(THETA[1]) + math.sqrt(3) / 2) < 1e-12
assert round(float(np.trapezoid(PROD[LIGHT], X[LIGHT])), 5) == 0.19148
assert round(float(np.trapezoid(PROD[~LIGHT], X[~LIGHT])), 5) == -0.19148
assert round(float(np.trapezoid(X1 * X2, X)), 5) == 0.14361

ALT = ("(a) The first two modes of the string 1 metre long, with its right half shaded for the heavier cord: mode 1 "
       "highlighted, one hump, and mode 2 dashed, up on the left half and down on the right half. (b) The product of "
       "the two modes times the mass per length, in grams per metre: a low highlighted hump of area plus 0.191 gram "
       "on the left half; at the knot it jumps up fourfold and then dips far down, for a total of minus 0.191 gram on "
       "the right half, so the two cancel. The dashed product without the weight has a small dip on the right and "
       "a total of 0.144 gram.")


@figure("f4-08-weight", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def weight(a, b):
    f = ph.Frame(a, (0, L_KN), (-1.15, 1.15), box=(0, 0, 2.0, 1.4))
    a.region([f(A_KN, -1.15), f(L_KN, -1.15), f(L_KN, 1.15), f(A_KN, 1.15)], color="muted")
    f.axes("x", "X", "m", "", xticks=[0, 0.5, 1], yticks=[-1, 0, 1], grid=False, xat=0)
    f.curve((X, X2), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((X, X1), color="accent", width=style.CURVE)
    a.label(f(0.3, float(knot(1, 0.3))), "X_1", pos="below right", size="small", color="accent", gap=2)
    a.label(f(0.36, 1.0), "X_2", pos="above", size="small", gap=2)
    a.caption = "the modes"

    g = ph.Frame(b, (0, L_KN), (-2.8, 3.0), box=(0, 0, 2.0, 1.4))
    for part in (LIGHT, ~LIGHT):
        pts = [g(X[part][0], 0)] + list(g.pts(X[part], PROD[part])) + [g(X[part][-1], 0)]
        b.region(pts, color="accent")
    g.axes("x", "\\mu X_1 X_2", "m", "g/m", xticks=[0, 0.5, 1], yticks=[-2, 0, 2], grid=False, xat=0)
    g.curve((X, X1 * X2), color="ink", width=style.VECTOR, dash="dashed")
    g.curve((X, PROD), color="accent", width=style.CURVE)
    b.label(g(0.25, 1.1), "+0.191\\,\\mathrm{g}", pos="center", size="small")
    b.label(g(0.78, -2.1), "-0.191\\,\\mathrm{g}", pos="below", size="small", gap=3)
    b.caption = "the products"

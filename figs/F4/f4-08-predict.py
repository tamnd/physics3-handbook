"""F4, Chapter 8, fig:stl-predict. A string 1.0 m long of two densities, and three candidate shapes of its first mode.

The light cord (1.0 g/m) on the left half, the heavy cord (4.0 g/m) on the right half drawn thick. A: the true mode
mirrored, its peak at 0.411 m in the light half; B: sin(pi x/L), symmetric about the knot; C: the true mode 1 of
_f4_08, knot(1, x), with its peak at 0.589 m in the heavy half (asserted). Each shape is scaled to a peak of 1.
"""

import math

import numpy as np
from _f4_08 import A_KN, L_KN, THETA, knot

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.linspace(0, L_KN, 801)
TRUE = knot(1, X) / np.max(knot(1, X))
PEAK = L_KN - A_KN * math.pi / (4 * THETA[0])
assert round(PEAK, 3) == 0.589 and abs(X[int(np.argmax(TRUE))] - PEAK) < 2e-3
SHAPES = [("A", TRUE[::-1]), ("B", np.sin(math.pi * X / L_KN)), ("C", TRUE)]

ALT = ("Three small drawings side by side, marked A, B and C. In each, a string is held at both ends; its left half "
       "is a thin line and its right half a thick line, for the heavier cord. Above it a highlighted hump shows a "
       "candidate shape of the first mode. In A the top of the hump lies over the thin left half, in B it lies over "
       "the knot in the middle, and in C it lies over the thick right half.")


@figure("f4-08-predict", size=(FULL, 1.3), alt=ALT)
def predict(c):
    for i, (name, y) in enumerate(SHAPES):
        f = ph.Frame(c, (0, L_KN), (-0.15, 1.2), box=(1.75 * i, 0, 1.75 * i + 1.4, 0.8))
        c.path([f(0, 0), f(A_KN, 0)], color="ink", width=style.CTRL)
        c.path([f(A_KN, 0), f(L_KN, 0)], color="ink", width=2.0)
        c.point(f(0, 0), r=1.8)
        c.point(f(L_KN, 0), r=1.8)
        f.curve((X, y), color="accent", width=style.CURVE)
        c.label(f(0.0, 1.15), name, pos="left", size="small", gap=2)

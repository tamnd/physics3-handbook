"""F4, Chapter 8, fig:stl-two-density (still of interactive/stl-string). The first three modes of the string of two
densities.

knot(n, x) of _f4_08: T = 4.0 N, 1.0 g/m on 0 < x < 0.5 m, 4.0 g/m on 0.5 < x < 1.0 m (shaded). Mode 1 at 19.232 Hz
(accent), mode 2 at 44.013 Hz, mode 3 at 63.246 Hz with a node at the knot (asserted). Each shape is scaled to a peak
of 1. On the heavy half each wave is half as long. The moving figure starts at 1 g/m and 4 g/m.
"""

import numpy as np
from _f4_08 import A_KN, F_KN, L_KN, knot

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.linspace(0, L_KN, 1201)
assert abs(float(knot(3, A_KN - 1e-12))) < 1e-9

ALT = ("Three graphs side by side of a string 1 metre long held at both ends, with its right half shaded for the "
       "heavier cord. (a) Mode 1 at 19.232 hertz, highlighted: one hump whose top lies a little to the right of the "
       "middle. (b) Mode 2 at 44.013 hertz: an upward hump on the left half and a smaller, narrower downward hump on "
       "the right half. (c) Mode 3 at 63.246 hertz: one hump on the light half and two shorter half-waves on the "
       "heavy half, with a still point at the knot.")


def panel(c, n, color):
    f = ph.Frame(c, (0, L_KN), (-1.2, 1.2), box=(0, 0, 1.5, 1.2))
    c.region([f(A_KN, -1.2), f(L_KN, -1.2), f(L_KN, 1.2), f(A_KN, 1.2)], color="muted")
    c.path([f(0, 0), f(L_KN, 0)], color="ink", width=style.AXIS)
    y = knot(n, X)
    f.curve((X, y / np.max(np.abs(y))), color=color, width=style.CURVE)
    c.point(f(0, 0), r=1.8)
    c.point(f(L_KN, 0), r=1.8)
    c.label(f(0.5 * A_KN, -1.2), f"{F_KN[n - 1]:.3f}\\,\\mathrm{{Hz}}", pos="below", size="small", gap=3)


@figure("f4-08-two-density", size=(FULL, 1.6), panels=3, share=True, alt=ALT)
def two_density(a, b, c):
    panel(a, 1, "accent")
    a.caption = "mode 1"
    panel(b, 2, "ink")
    b.caption = "mode 2"
    panel(c, 3, "ink")
    c.caption = "mode 3"

"""F4, Chapter 8, fig:stl-exr-cone (exr:stl-cone). A copper cone cut off at both ends, its section growing as x^2.

(a) The rod from x0 = 0.10 m to x1 = 0.30 m, measured from the tip of the full cone (dotted lines), inside foam, with
both ends in ice water at 0 C. (b) Its first mode X1 = sin(pi (x - x0)/l)/x with l = 0.20 m, scaled to a peak of 1
(accent); the peak at 0.178 m, where tan(k (x - x0)) = k x with k = pi/l (asserted), and the middle 0.20 m (dashed).
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

X0, X1 = 0.10, 0.30
ELL = X1 - X0
K = math.pi / ELL
X = np.linspace(X0, X1, 801)
MODE = np.sin(K * (X - X0)) / X
MODE = MODE / np.max(MODE)
lo, hi = X0 + 0.01, X0 + ELL / 2
for _ in range(60):
    mid = (lo + hi) / 2
    if math.tan(K * (mid - X0)) < K * mid:
        lo = mid
    else:
        hi = mid
PEAK = (lo + hi) / 2
assert round(PEAK, 3) == 0.178 and abs(X[int(np.argmax(MODE))] - PEAK) < 1e-3

ALT = ("(a) A cone cut off at both ends, lying on its side and widening from left to right, inside a shaded layer "
       "of foam; dotted lines run on from its thin end to the tip of the full cone. Both ends are marked 0 degrees "
       "Celsius, and the positions 0.1 and 0.3 metre are marked below. (b) The first mode against x from 0.1 to 0.3 "
       "metre: a highlighted hump, zero at both ends, with its top at 0.178 metre, left of a dashed line at the "
       "middle, 0.2 metre.")


@figure("f4-08-exr-cone", size=(WIDE, 1.5), panels=2, share=False, alt=ALT)
def exr_cone(a, b):
    s = 0.6
    a.region([(X0 * 10 - 0.08, -s * X1 - 0.1), (X1 * 10 + 0.08, -s * X1 - 0.1), (X1 * 10 + 0.08, s * X1 + 0.1),
              (X0 * 10 - 0.08, s * X1 + 0.1)], color="muted")
    a.polygon([(X0 * 10, -s * X0), (X1 * 10, -s * X1), (X1 * 10, s * X1), (X0 * 10, s * X0)], fill="white",
              color="ink", width=style.VECTOR)
    for sign in (1, -1):
        a.path([(0, 0), (X0 * 10, sign * s * X0)], color="muted", width=style.CTRL, dash="dotted")
    a.point((0, 0), r=1.5)
    for x in (X0, X1):
        a.label((x * 10, -s * X1 - 0.1), f"{x:.1f}\\,\\mathrm{{m}}", pos="below", size="small", gap=2)
        a.label((x * 10, s * X1 + 0.1), "0\\,^{\\circ}\\mathrm{C}", pos="above", size="small", gap=2)
    a.caption = "the rod"

    f = ph.Frame(b, (X0, X1), (0, 1.15), box=(0, 0, 1.8, 1.1))
    f.axes("x", "X_1", "m", "", xticks=[0.1, 0.2, 0.3], yticks=[0, 0.5, 1], grid=False)
    b.path([f(0.2, 0), f(0.2, 1.15)], color="ink", width=style.VECTOR, dash="dashed")
    f.curve((X, MODE), color="accent", width=style.CURVE)
    f.point(PEAK, 1.0, r=2.0)
    b.label(f(PEAK, 1.0), "0.178", pos="above left", size="small", gap=3)
    b.caption = "the first mode"

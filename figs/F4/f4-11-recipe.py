"""F4, Chapter 11, fig:grn-recipe. The recipe G = u1(x_<) u2(x_>)/C for the heated wire, with mL = 4.24.

In units of L. (a) u1 = sinh(mx)/sinh(mL), zero at the left end, solid; u2 = sinh(m(L - x))/sinh(mL), zero at the
right end, dashed; each is 1 at its far end. (b) G for x' = L/3, in units of 1/(kA m): sinh(m x_<) sinh(m(L - x_>))
/sinh(mL), 0.469 at x' (asserted), in the accent; the two multiples carried on past x' thin and dashed, to show
which solution each side is. The slope drops by 1/p = 1/kA at x' (asserted from the two one-sided slopes).
"""

import math

import numpy as np

from _f4_11 import WL, WM

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ML = WM * WL
XS = np.linspace(0, 1, 301)
U1 = np.sinh(ML * XS) / math.sinh(ML)
U2 = np.sinh(ML * (1 - XS)) / math.sinh(ML)
XP = 1 / 3
A1 = math.sinh(ML * (1 - XP)) / math.sinh(ML)
A2 = math.sinh(ML * XP) / math.sinh(ML)
GP = A1 * math.sinh(ML * XP)
assert round(ML, 2) == 4.24 and round(GP, 3) == 0.469
# slopes in units of 1/kA (d/dx of G with x in metres times kA m / m): left minus right is 1
left = A1 * math.cosh(ML * XP) * ML / ML
right = -A2 * math.cosh(ML * (1 - XP)) * ML / ML
assert abs((left - right) - 1) < 1e-12

ALT = ("(a) Two curves across the wire from 0 to L: one starts at zero at the left end and climbs ever more steeply "
       "to 1 at the right end, the other, dashed, is its mirror image, zero at the right end. (b) The Green's "
       "function for a load at a third of the length, highlighted: it climbs like the first curve to a peak at the "
       "load and falls like the second curve to the right end, with a corner at the load; thin dashed lines show "
       "each curve carried on past the load.")


@figure("f4-11-recipe", size=(FULL, 1.8), panels=2, share=False, alt=ALT)
def recipe(a, b):
    f = ph.Frame(a, (0, 1), (0, 1.1), box=(0, 0, 2.4, 1.6))
    f.axes("x", "", "", "", xticks=[0, 1], xticklabels=["0", "L"], yticks=[0, 1], grid=False)
    f.curve((XS, U1), color="ink", width=style.VECTOR)
    f.curve((XS, U2), color="ink", width=style.VECTOR, dash="dashed")
    a.label(f(0.88, float(np.interp(0.88, XS, U1))), "u_1", pos="left", size="small", gap=4)
    a.label(f(0.12, float(np.interp(0.12, XS, U2))), "u_2", pos="right", size="small", gap=4)
    a.caption = "the two solutions"

    g = ph.Frame(b, (0, 1), (0, 0.8), box=(0, 0, 2.4, 1.6))
    up1, up2 = A1 * np.sinh(ML * XS), A2 * np.sinh(ML * (1 - XS))
    g.axes("x", "G", "", "", xticks=[0, XP, 1], xticklabels=["0", "x'", "L"], yticks=[], grid=False)
    lo, hi = XS <= XP, XS >= XP
    g.curve((XS[up1 <= 0.8], up1[up1 <= 0.8]), color="muted", width=style.CONSTR, dash="dashed")
    g.curve((XS[up2 <= 0.8], up2[up2 <= 0.8]), color="muted", width=style.CONSTR, dash="dashed")
    g.curve((np.r_[XS[lo], XP], np.r_[A1 * np.sinh(ML * XS[lo]), GP]), color="accent")
    g.curve((np.r_[XP, XS[hi]], np.r_[GP, A2 * np.sinh(ML * (1 - XS[hi]))]), color="accent")
    b.label(g(0.27, float(A1 * np.sinh(ML * 0.27))), "\\propto u_1", pos="left", size="small", gap=4)
    b.label(g(0.6, float(A2 * np.sinh(ML * 0.4))), "\\propto u_2", pos="above right", size="small", gap=3)
    b.caption = "the Green's function"

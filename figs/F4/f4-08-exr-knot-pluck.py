"""F4, Chapter 8, fig:stl-exr-knot-pluck (exr:stl-knot-pluck). The string of two densities pulled aside 5 mm at the
knot.

knot_pluck and SHARE_KN of _f4_08. (a) The start, a tent 5 mm high at the knot (accent), and the sum of the first two
modes c1 X1 + c2 X2 with c1 = 4.473 mm and c2 = 0.854 mm (dashed, asserted); the heavy half shaded. (b) The shares of
the energy in modes 1 to 5: 73.0, 13.9, 0, 4.0 and 2.3 % (asserted).
"""

import numpy as np
from _f4_08 import A_KN, C_KN, H_KN, L_KN, SHARE_KN, knot

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

X = np.linspace(0, L_KN, 1201)
START = 1e3 * H_KN * np.where(X < A_KN, X / A_KN, (L_KN - X) / (L_KN - A_KN))
TWO = 1e3 * (C_KN[0] * knot(1, X) + C_KN[1] * knot(2, X))
SH = [100 * s for s in SHARE_KN]
assert [round(1e3 * c, 3) for c in C_KN[:2]] == [4.473, 0.854]
assert [round(s, 1) for s in SH] == [73.0, 13.9, 0.0, 4.0, 2.3]

ALT = ("(a) A string 1 metre long, its right half shaded for the heavier cord, pulled aside into a highlighted tent "
       "5 millimetres high at the knot in the middle. A dashed curve, the sum of the first two modes, follows the "
       "tent with a rounded top. (b) Bars for the share of the energy in modes 1 to 5, in per cent: 73.0, 13.9, "
       "none for mode 3, 4.0 and 2.3.")


@figure("f4-08-exr-knot-pluck", size=(WIDE, 1.6), panels=2, ratios=(2.1, 1.9), share=False, alt=ALT)
def exr_knot_pluck(a, b):
    f = ph.Frame(a, (0, L_KN), (-0.6, 6.0), box=(0, 0, 1.9, 1.2))
    a.region([f(A_KN, -0.6), f(L_KN, -0.6), f(L_KN, 6.0), f(A_KN, 6.0)], color="muted")
    f.axes("x", "u", "m", "mm", xticks=[0, 0.5, 1], yticks=[0, 5], grid=False, xat=0)
    f.curve((X, TWO), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((X, START), color="accent", width=style.CURVE)
    a.caption = "the start"

    g = ph.Frame(b, (0.3, 5.7), (0, 80), box=(0, 0, 1.7, 1.2))
    g.axes("n", "E_n/E", "", "\\%", xticks=range(1, 6), yticks=[0, 20, 40, 60, 80], grid=False)
    for n, v in enumerate(SH, 1):
        if v > 1e-6:
            b.polygon([g(n - 0.3, 0), g(n + 0.3, 0), g(n + 0.3, v), g(n - 0.3, v)], fill="accent", color="accent",
                      width=style.CTRL)
    b.caption = "the shares"

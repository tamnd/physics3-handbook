"""F4, Chapter 8, fig:stl-exr-bead (exr:stl-bead). A hanging chain with a bead of the mass m mu L at its lower end.

bead_solve and bead_lam of _f4_08 (RK4 and bisection). (a) The first mode for m = 1, lam1 L = 1.11603 (asserted
there), 1 at the lower end (accent), and the straight trial 1 - u (dashed), the height up the page, the bead drawn at
the lower end. (b) The exact lam1 L (accent) and the straight bound (1/2 + m)/(1/3 + m) (dashed) against m from 0 to
10, with the level 1 of the simple pendulum (dotted). The bound lies above the exact value everywhere (asserted).
"""

import numpy as np
from _f4_08 import bead_lam, bead_solve

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

LAM1 = bead_lam(1.0)
US, XS = bead_solve(LAM1, 1.0)
MS = np.concatenate(([0.0], np.geomspace(0.02, 10, 29)))
EXACT = np.array([bead_lam(m) for m in MS])
MF = np.linspace(0, 10, 401)
BOUND = (0.5 + MF) / (1 / 3 + MF)
assert round(LAM1, 5) == 1.11603 and abs(XS[-1]) < 1e-9
assert all((0.5 + m) / (1 / 3 + m) > e for m, e in zip(MS, EXACT))

ALT = ("(a) A hanging chain with a small ball at its lower end, with the height up the page: the first mode for a "
       "bead as heavy as the chain, highlighted, is nearly straight and bends a little near the bottom, and the "
       "dashed straight trial lies close to it. (b) The exact value of lambda L, highlighted, and the dashed bound "
       "from the straight trial against the mass ratio m from 0 to 10: the bound starts at 1.5 and the exact curve "
       "at 1.4458, and both fall toward a dotted level line at 1, close together for a heavy bead.")


@figure("f4-08-exr-bead", size=(WIDE, 1.8), panels=2, ratios=(1.4, 2.6), share=False, alt=ALT)
def exr_bead(a, b):
    f = ph.Frame(a, (0, 1.2), (0, 1), box=(0, 0, 1.2, 1.4))
    f.axes("Y", "x/L", "", "", xticks=[0, 1], yticks=[0, 0.5, 1], grid=False)
    f.curve((1 - US, US), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((XS, US), color="accent", width=style.CURVE)
    ph.ball(a, f(1.0, 0.0), r=0.06)
    a.caption = "$m = 1$"

    g = ph.Frame(b, (0, 10), (0.9, 1.55), box=(0, 0, 2.4, 1.4))
    g.axes("m", "\\lambda_1 L", "", "", xticks=[0, 2, 4, 6, 8, 10], yticks=[1.0, 1.2, 1.4], grid=False)
    b.path([g(0, 1), g(10, 1)], color="muted", width=style.CTRL, dash="dotted")
    g.curve((MF, BOUND), color="ink", width=style.VECTOR, dash="dashed")
    g.curve((MS, EXACT), color="accent", width=style.CURVE)
    b.caption = "the lowest eigenvalue"

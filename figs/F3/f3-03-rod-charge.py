"""F3, Chapter 3, fig:itg-rod-charge. The charge density lambda = lambda0 a/x of ex:itg-rod-charge.

lambda0 = 2.0 nC/m, a = 0.10 m, b = 0.50 m, so lambda falls from 2.0 to 0.40 nC/m. The area under the curve is
Q = lambda0 a ln(b/a) = 0.3219 nC (asserted); the first fifth of the rod, from 0.10 to 0.18 m, holds 37 percent of
it (asserted), which the figure shows as the darker part.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

L0, A, B = 2.0, 0.10, 0.50
Q = L0 * A * math.log(B / A)
assert abs(Q - 0.3219) < 5e-5
XF = A + (B - A) / 5
assert abs(L0 * A * math.log(XF / A) / Q - 0.365) < 0.005

ALT = ("A graph of the charge density lambda in nanocoulombs per metre, from 0 to 2, against the position x in "
       "metres, from 0 to 0.5. A curve starts at 2.0 at x = 0.1 and falls, fast at first and then slowly, to 0.4 at "
       "x = 0.5. The area under it is shaded and labelled Q; the part from 0.1 to 0.18 is shaded darker.")


def lam(x):
    return L0 * A / x


@figure("f3-03-rod-charge", size=(WIDE, 2.3), alt=ALT)
def rodcharge(c):
    f = ph.Frame(c, (0, 0.55), (0, 2.2), box=(0, 0, 3.0, 1.8))
    f.axes("x", "\\lambda", "m", "nC/m", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5], yticks=[0, 0.5, 1.0, 1.5, 2.0],
           grid=False)
    pts = f.fn(lam, A, B)
    c.region([f(A, 0), *pts, f(B, 0)])
    c.region([f(A, 0), *f.fn(lam, A, XF, 40), f(XF, 0)], k=style.REGION_STRONG)
    f.curve(lam, A, B)
    c.label(f(0.3, 0.3), "Q")

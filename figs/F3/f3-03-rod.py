"""F3, Chapter 3, fig:itg-rod. A rod that gets denser along it, its element, and its density.

(a) The rod, shaded darker where it is denser, with the element of length dx at x. (b) The density of ex:itg-rod,
lambda = 0.50 + 0.75 x kg/m on 0 <= x <= 2.00 m. The area under it is M = 2.50 kg and the centre of mass is at
x_cm = 1.20 m (asserted).
"""

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

L = 2.0


def lam(x):
    return 0.50 + 0.75 * x


xs = np.linspace(0, L, 200001)
M = float(np.trapezoid(lam(xs), xs))
XCM = float(np.trapezoid(xs * lam(xs), xs)) / M
assert abs(M - 2.50) < 1e-9 and abs(XCM - 1.20) < 1e-9

ALT = ("(a) A long thin rod along an x axis from 0 to L, shaded light grey at the left end and darker toward the "
       "right end. A short piece of it at the position x is shaded in colour, with a brace d x under it and the "
       "label d m = lambda of x d x above it. (b) A graph of the density lambda in kilograms per metre, from 0 to "
       "2, against x in metres, from 0 to 2. A straight line rises from 0.5 at x = 0 to 2.0 at x = 2, and the area "
       "under it is shaded and labelled M. A mark on the x axis at 1.2 shows the centre of mass.")


@figure("f3-03-rod", size=(FULL, 2.0), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def rod(a, b):
    n, w, h, xe, de = 24, 3.0, 0.3, 1.9, 0.14
    for i in range(n):
        x0 = i * w / n
        a.polygon([(x0, 0), (x0 + w / n, 0), (x0 + w / n, h), (x0, h)], fill=tint("ink", 0.92 - 0.3 * i / n),
                  color=None)
    a.polygon([(0, 0), (w, 0), (w, h), (0, h)], width=style.VECTOR)
    a.polygon([(xe, 0), (xe + de, 0), (xe + de, h), (xe, h)], fill=tint("accent", style.REGION_STRONG),
              color="accent")
    a.label((xe + de / 2, h), "\\mathrm{d}m = \\lambda(x)\\,\\mathrm{d}x", pos="above")
    a.brace((xe + de, -0.06), (xe, -0.06), "\\mathrm{d}x")
    a.path([(0, -0.55), (w + 0.35, -0.55)], color="ink", width=style.AXIS, arrow="->")
    for x, t in ((0, "0"), (xe, "x"), (w, "L")):
        a.tick((x, -0.55), (0, 1))
        a.label((x, -0.55), t, pos="below")
    a.caption = "the rod and its element"

    f = ph.Frame(b, (0, L), (0, 2.2), box=(0, 0, 2.6, 1.5))
    f.axes("x", "\\lambda", "m", "kg/m", xticks=[0, 0.5, 1.0, 1.5, 2.0], yticks=[0, 0.5, 1.0, 1.5, 2.0], grid=False)
    b.region([f(0, 0), f(L, 0), f(L, lam(L)), f(0, lam(0))])
    f.curve(lam, 0, L)
    b.label(f(0.55, 0.55), "M")
    b.helper(f(XCM, 0), f(XCM, lam(XCM)))
    ph.cm_mark(b, f(XCM, 0.35), r=0.07)
    b.label(f(XCM, 0.35) + (0.08, 0), "x_\\mathrm{cm}", pos="right")
    b.caption = "the density"

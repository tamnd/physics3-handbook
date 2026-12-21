"""F3, Chapter 3, fig:itg-parts. Integration by parts as two areas that fill a rectangle.

A curve rises from (u(a), v(a)) = (0.6, 0.5) to (u(b), v(b)) = (2.6, 1.8) (units of the drawing). The area under it
plus the area left of it is u(b) v(b) - u(a) v(a) = 4.38 (asserted numerically).
"""

import numpy as np

from phb.figlib import figure, style

UA, VA, UB, VB = 0.6, 0.5, 2.6, 1.8
t = np.linspace(0, 1, 401)
U = UA + (UB - UA) * t
V = VA + (VB - VA) * t ** 2
assert abs(np.trapezoid(V, U) + np.trapezoid(U, V) - (UB * VB - UA * VA)) < 1e-4

ALT = ("Axes u to the right and v up. A curve rises from the point u of a, v of a to the point u of b, v of b, "
       "bending up. The region under the curve, down to the u axis between u of a and u of b, is shaded in colour "
       "and labelled the integral of v d u. The region left of the curve, out to the v axis between v of a and v of "
       "b, is shaded grey and labelled the integral of u d v. The small rectangle in the corner at the origin, of "
       "the sides u of a and v of a, is left white.")


@figure("f3-03-parts", size=(3.6, 2.5), alt=ALT)
def parts(c):
    c.path([(0, 0), (UB + 0.5, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0, 0), (0, VB + 0.4)], color="ink", width=style.AXIS, arrow="->")
    c.label((UB + 0.5, 0), "u", pos="right")
    c.label((0, VB + 0.4), "v", pos="above")
    c.region([(UA, 0), *zip(U, V, strict=True), (UB, 0)])
    c.region([(0, VA), *zip(U, V, strict=True), (0, VB)], color="ink", k=0.88)
    c.curve(np.stack([U, V], axis=1))
    for p in ((UA, VA), (UB, VB)):
        c.point(p)
    c.helper((UA, 0), (UA, VA))
    c.helper((0, VA), (UA, VA))
    c.helper((UB, 0), (UB, VB))
    c.helper((0, VB), (UB, VB))
    for x, s in ((UA, "u(a)"), (UB, "u(b)")):
        c.tick((x, 0), (0, 1))
        c.label((x, 0), s, pos="below")
    for y, s in ((VA, "v(a)"), (VB, "v(b)")):
        c.tick((0, y), (1, 0))
        c.label((0, y), s, pos="left")
    c.label((1.9, 0.45), "\\int v\\,\\mathrm{d}u")
    c.label((0.75, 1.3), "\\int u\\,\\mathrm{d}v")

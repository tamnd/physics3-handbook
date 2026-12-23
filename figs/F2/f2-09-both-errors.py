"""F2, Chapter 9, fig:lsq-both-errors. Error bars in x and in y, and the effective uncertainty (sec:lsq-residuals).

A schematic with no data: a line of slope B and one point near it with a horizontal bar +-u(x) and a vertical bar
+-u(y), drawn much larger than any bar of the pendulum. A dashed segment parallel to the line carries the right half of
the horizontal bar along the line; it rises by B u(x), marked by a dimension beside it. At the right a right triangle
has the legs u(y), upright, and B u(x), flat, drawn at the lengths of the bars, and its long side is
u_eff = sqrt(u(y)^2 + B^2 u(x)^2). The asserts check the triangle against the bars.
"""

import math

from phb.figlib import figure, style
from phb.figlib import physics as ph

B, A0 = 0.55, 0.75                                   # the line y = A0 + B x, in the units of the drawing
X0, Y0 = 2.2, 1.0                                    # the point
UX, UY = 1.1, 0.4                                    # its bars
BUX = B * UX
UEFF = math.hypot(UY, BUX)
T0 = (4.6, 0.35)                                     # the right angle of the triangle
assert Y0 + UY < A0 + B * X0 - 0.3 and UEFF > max(UY, BUX)    # the point and its bars lie below the line
assert Y0 < A0 + B * (X0 - UX) - 0.3
assert T0[1] + UY < A0 + B * T0[0] - 1.0            # the triangle lies well below the line

ALT = ("A schematic with no numbers. A straight line, labelled slope B, rises from lower left to upper right. A dot "
       "lies a little below the line, with a horizontal error bar labelled u(x) under its right half and a "
       "vertical error bar labelled u(y) beside its upper half. A dashed segment runs from the dot parallel to the "
       "line to the level of the right end of the horizontal bar, and a short upright double arrow beside it, "
       "labelled B u(x), marks how far it rises. Below the line at the right, a right triangle has an upright side "
       "labelled u(y), a flat side labelled B u(x), and a long side labelled u_eff.")


@figure("f2-09-both-errors", size=(3.6, 2.1), alt=ALT)
def both_errors(c):
    c.segment((0, A0), (6.0, A0 + B * 6.0), color="accent", width=style.CURVE)
    c.label((5.2, A0 + B * 5.2), r"\text{slope } B", pos="above left", gap=4, color="accent")
    ph.errorbars(c, [X0], [Y0], yerr=UY, xerr=UX, color="ink", r=2.0, cap=4.0)
    c.label((X0 + UX / 2, Y0), "u(x)", pos="below", gap=3)
    c.label((X0, Y0 + 0.7 * UY), "u(y)", pos="left", gap=3)
    c.segment((X0, Y0), (X0 + UX, Y0 + BUX), color="ink", width=style.CTRL, dash="dashed")
    c.segment((X0 + UX, Y0), (X0 + UX, Y0 + BUX), color="muted", width=style.CONSTR, dash="dotted")
    ph.dimension(c, (X0 + UX + 0.25, Y0), (X0 + UX + 0.25, Y0 + BUX), None, color="ink")
    c.label((X0 + UX + 0.25, Y0 + BUX / 2), r"B\,u(x)", pos="right", gap=4)
    p, q, r = T0, (T0[0] - BUX, T0[1]), (T0[0], T0[1] + UY)
    c.polygon([p, q, r], color="ink", width=style.VECTOR)
    c.right_angle(p, q, r)
    c.label(((p[0] + q[0]) / 2, p[1]), r"B\,u(x)", pos="below", gap=3)
    c.label((p[0], (p[1] + r[1]) / 2), "u(y)", pos="right", gap=3)
    c.label(((q[0] + r[0]) / 2, (q[1] + r[1]) / 2), r"u_\mathrm{eff}", pos="above left", gap=3, color="accent")
    c.segment(q, r, color="accent", width=style.CURVE)

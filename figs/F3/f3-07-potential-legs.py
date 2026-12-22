"""F3, Chapter 7, fig:lsi-potential-legs. The potential of F = (2xy, x^2), found along two legs.

The contour lines of phi = x^2 y at 0.25, 0.5, 1, 1.5 and 2 (thin, grey), the arrows of F (length 0.18 |F|, cut at
0.3) and the two legs from O to the point Q = (1.2, 1.5): along the x axis, where y = 0 and F_x = 2xy = 0, so the
integral is 0; then up the line x = 1.2, where F_y = x^2 = 1.44, so the integral is 1.44 x 1.5 = 2.16 = phi(Q)
(asserted). The arrows cross the contour lines at a right angle, as for any gradient.
"""

import numpy as np
from _f3_05 import arrow_grid, contours, level_label, sample
from _f3_07 import f_grad, line_integral, phi

from phb.figlib import figure, style

Q = (1.2, 1.5)
leg1 = line_integral(f_grad, lambda t: np.array([Q[0] * t, 0.0]), lambda t: np.array([Q[0], 0.0]))
leg2 = line_integral(f_grad, lambda t: np.array([Q[0], Q[1] * t]), lambda t: np.array([0.0, Q[1]]))
assert leg1 == 0.0 and abs(leg2 - 2.16) < 1e-12 and abs(phi(*Q) - 2.16) < 1e-12
BOX = (0.0, 1.6, 0.0, 2.0)
GRID = sample(phi, BOX, n=100)
LEVELS = [0.25, 0.5, 1.0, 1.5, 2.0]

ALT = ("A square region with thin grey curves where x squared times y is 0.25, 0.5, 1, 1.5 and 2; they come down "
       "from the top and bend to the right, like hyperbolas. Arrows of the field cross them at a right angle. From "
       "the origin O a path runs along the x axis to x equal to 1.2, marked zero, and then up to the point Q at "
       "height 1.5, marked 2.16.")


@figure("f3-07-potential-legs", size=(3.4, 2.7), alt=ALT)
def potential_legs(c):
    c.view(-0.35, 2.0, -0.35, 2.3)
    c.axes(0, 1.6, 0, 2.0, xlabel="x", ylabel="y", xticks=[1], yticks=[1, 2])
    lines = contours(c, GRID, LEVELS, color="muted", width=style.CONSTR)
    for lv in (0.5, 1.0, 2.0):
        level_label(c, lines[lv], f"{lv:g}", near=(1.5, lv / 2.25))
    arrow_grid(c, f_grad, np.arange(0.2, 1.61, 0.4), np.arange(0.3, 2.01, 0.45), scale=0.15, cap=0.25,
               least=0.05, color="ink", skip=lambda x, y: abs(x - Q[0]) < 0.25)
    c.path([(0, 0), (Q[0], 0), Q], color="accent", width=style.CURVE)
    c.path([(0.5, 0), (0.62, 0)], color="accent", width=style.CURVE, arrow="->")
    c.path([(Q[0], 0.45), (Q[0], 0.57)], color="accent", width=style.CURVE, arrow="->")
    c.label((0.6, 0), r"0", pos="above", color="accent", gap=3)
    c.label((Q[0], 0.95), r"1.44 \times 1.5", pos="left", color="accent", gap=4, halo=True, size="footnotesize")
    c.point(Q, r"Q", pos="above")
    c.label(Q, r"\varphi = 2.16", pos="left", gap=4, size="footnotesize", halo=True)

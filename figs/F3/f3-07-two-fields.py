"""F3, Chapter 7, fig:lsi-two-fields. Three paths from O to P in two fields.

The paths from O = (0, 0) to P = (1, 2): C1 the straight line y = 2x, C2 the parabola y = 2x^2, and C3 the two legs
along the x axis to (1, 0) and then up to P. (a) In F = (2xy, x^2), the gradient of x^2 y, the work is 2 on each path.
(b) In the swirl F = (-y, x) it is 0 on C1, 2/3 on C2 and 2 on C3 (all asserted in _f3_07). The arrows have the length
0.16 |F|, cut at 0.24.
"""

import numpy as np
from _f3_05 import arrow_grid, line_with_arrow
from _f3_07 import PATHS, f_grad, legs, line_integral, swirl

from phb.figlib import FULL, figure, style

WORK = {"grad": [line_integral(f_grad, *PATHS[k]) for k in ("line", "parabola")] + [legs(f_grad)],
        "swirl": [line_integral(swirl, *PATHS[k]) for k in ("line", "parabola")] + [legs(swirl)]}
assert np.allclose(WORK["grad"], [2, 2, 2]) and np.allclose(WORK["swirl"], [0, 2 / 3, 2])
XS = np.arange(0.0, 1.41, 0.35)
YS = np.arange(0.0, 2.41, 0.4)

ALT = ("Two drawings of the same three paths from the origin O to the point P at x equal to 1 and y equal to 2, "
       "over two fields of arrows. C1 is the straight line from O to P, C2 a parabola below it that starts level "
       "and bends up, and C3 runs along the x axis to x equal to 1 and then straight up to P. (a) The arrows are "
       "small near O and grow and turn upward toward P; the work is 2 on each of the three paths. (b) The arrows go "
       "round the origin anticlockwise; the work is 0 on C1, two thirds on C2 and 2 on C3.")


def paths(c):
    line = np.array([PATHS["line"][0](t) for t in np.linspace(0, 1, 41)])
    para = np.array([PATHS["parabola"][0](t) for t in np.linspace(0, 1, 81)])
    legs_ = np.array([(0, 0), (1, 0), (1, 2)], float)
    line_with_arrow(c, line, color="accent", width=style.CURVE, at=0.55, head=0.07)
    line_with_arrow(c, para, color="accent", width=style.CURVE, at=0.6, head=0.07)
    c.path(legs_, color="ink", width=style.CURVE, dash="dashed")
    c.label(line[22], r"C_1", pos="above left", color="accent", gap=2, halo=True)
    c.label(para[50], r"C_2", pos="below right", color="accent", gap=2, halo=True)
    c.label((1.0, 1.0), r"C_3", pos="right", gap=3, halo=True)
    c.point((0, 0), "O", pos="below left")
    c.point((1, 2), "P", pos="above")


@figure("f3-07-two-fields", size=(FULL, 2.7), panels=2, alt=ALT)
def two_fields(a, b):
    for c, f, cap in ((a, f_grad, "F = (2xy, x^2)"), (b, swirl, "F = (-y, x)")):
        c.view(-0.25, 1.6, -0.3, 2.45)
        arrow_grid(c, f, XS, YS, scale=0.16, cap=0.24, least=0.05, color="muted")
        paths(c)
    a.caption = r"$\mathbf{F} = (2xy,\ x^2)$"
    b.caption = r"$\mathbf{F} = (-y,\ x)$"

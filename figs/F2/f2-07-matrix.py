"""F2, Chapter 7, fig:cov-matrix. The uncertainty matrix of the two lengths ell and d of the pendulum of Chapter 5,
both read with one tape (ex:cov-pendulum, _f2_07).

(a) The matrix in mm^2 as a grid of two by two cells, each shaded by the size of its number: 0.250 and 1.583 on the
diagonal, 0.083 off it. (b) The ellipse of one standard uncertainty of the errors of ell and d, in mm, nearly upright
because r = 0.13, with three dashed lines of constant L = ell + d: L - u(L), L and L + u(L), u(L) = 1.414 mm. The
ellipse touches the outer two lines, since its reach along (1, 1) is u(L). The asserts check the numbers.
"""

import math

import numpy as np

from _f2_07 import COV_ELL_D, P5_U_D, P5_U_ELL, U_L5

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

V = np.array([[P5_U_ELL ** 2, COV_ELL_D], [COV_ELL_D, P5_U_D ** 2]]) * 1e6        # mm^2
CELLS = [[f"{V[i, j]:.3f}" for j in range(2)] for i in range(2)]
UL = U_L5 * 1000
assert CELLS == [["0.250", "0.083"], ["0.083", "1.583"]] and f"{UL:.3f}" == "1.414"
assert abs(math.sqrt(V.sum()) - UL) < 1e-9

ALT = ("Two panels. (a) A grid of two by two cells with the rows and the columns labelled ell and d. The cells hold "
       "0.250 and 0.083 in the first row and 0.083 and 1.583 in the second; the cell 1.583 is the darkest and 0.083 "
       "the lightest; below the grid is the unit mm squared. (b) Axes of the error of ell, from -2 to 1 mm, and the error of d, from -3 to 2 mm. A narrow, nearly upright "
       "ellipse about the origin, and three parallel dashed lines falling at 45 degrees, each labelled at its "
       "right end: L - u(L), L and L + u(L). The middle line runs through the centre and the outer two touch the ellipse.")


def grid(c):
    s = 0.85
    names = (r"\ell", "d")
    vmax = V.max()
    for i in range(2):
        for j in range(2):
            x0, y0 = j * s, (1 - i) * s
            k = 0.85 - 0.6 * V[i, j] / vmax
            c.polygon([(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)], color="ink", width=style.CTRL,
                      fill=tint("accent", k))
            c.label((x0 + s / 2, y0 + s / 2), CELLS[i][j], pos="center", gap=0)
        c.label((0, (1 - i) * s + s / 2), names[i], pos="left", gap=4)
        c.label((i * s + s / 2, 2 * s), names[i], pos="above", gap=4)
    c.label((s, -0.05), r"\mathrm{mm^2}", pos="below", gap=4)


def ellipse(c):
    x0, x1, y0, y1 = -2.0, 1.4, -3.2, 2.0          # mm
    xe = 1.0                                       # the lines of constant L end here, with their labels
    k = 2.2 / (y1 - y0)
    f = ph.Frame(c, (x0, x1), (y0, y1), box=(0, 0, k * (x1 - x0), 2.2))
    assert abs(f.kx - f.ky) < 1e-12
    f.axes("", r"\delta d", "", "mm", xticks=(-2, -1, 0, 1), yticks=(-3, -2, -1, 0, 1, 2), grid=False, over=0.12)
    c.label(f((x0 + x1) / 2, y0), ph.quantity(r"\delta\ell", "mm"), pos="below", gap=14)
    w, vec = np.linalg.eigh(V)
    big = vec[:, 1]
    ang = math.degrees(math.atan2(big[1], big[0]))
    ph.ellipse(c, f(0, 0), math.sqrt(w[1]) * f.kx, math.sqrt(w[0]) * f.kx, angle=ang, color="accent",
               width=style.CURVE, fill=tint("accent", 0.85))
    for n, lab in ((-1, r"L - u(L)"), (0, "L"), (1, r"L + u(L)")):
        s = n * UL                                   # the line dl + dd = s
        xa = max(x0, s - y1)
        assert y0 + 0.7 <= s - xe and s - xa <= y1
        c.segment(f(xa, s - xa), f(xe, s - xe), color="muted", width=style.CTRL, dash="dashed")
        c.label(f(xe, s - xe), lab, pos="right", gap=3, size="footnotesize")


@figure("f2-07-matrix", size=(FULL, 2.5), panels=2, share=False, ratios=(1, 1.4), alt=ALT)
def matrix(a, b):
    grid(a)
    ellipse(b)

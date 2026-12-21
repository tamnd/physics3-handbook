"""F3, Chapter 6, fig:dvc-laplacian. The Laplacian compares a value with the mean of its four neighbours.

(a) The top of a hill, f = -(x^2 + y^2) in units of the drawing: contours (circles) and the point with its four
neighbours at the distance h = 1; each neighbour is lower, marked with a minus; the mean is lower by h^2 = 1, and
(h^2/4) nabla^2 f = (1/4)(-4) = -1 (asserted). (b) A saddle, f = x^2 - y^2: the neighbours along x are higher (plus),
along y lower (minus), their mean equals the value at the point, and nabla^2 f = 0 (asserted).
"""

import numpy as np
from _f3_06 import contour_grid

from phb.figlib import WIDE, figure, style


def top(x, y):
    return -(x * x + y * y)


def saddle(x, y):
    return x * x - y * y


NB = ((1, 0), (-1, 0), (0, 1), (0, -1))
for f, lap in ((top, -4.0), (saddle, 0.0)):
    mean = sum(f(*p) for p in NB) / 4
    assert abs((mean - f(0, 0)) - lap / 4) < 1e-12

ALT = ("Two contour maps, each with a point at the centre and four neighbours at the same distance h, to the left, "
       "right, above and below. (a) The top of a hill, with circles round the point: all four neighbours are lower "
       "and are marked with minus signs. (b) A saddle, with contours shaped like crossed hyperbolas: the neighbours "
       "to the left and right are higher and marked plus, the neighbours above and below are lower and marked "
       "minus.")


@figure("f3-06-laplacian", size=(WIDE, 2.0), panels=2, alt=ALT)
def laplacian(a, b):
    xs = np.linspace(-1.8, 1.8, 121)
    for c, f, levels, signs in ((a, top, (-0.5, -1.0, -2.0, -3.0), "----"),
                                (b, saddle, (-2.0, -1.0, -0.4, 0.4, 1.0, 2.0), "++--")):
        c.view(-1.8, 1.8, -1.8, 1.8)
        F = np.array([[f(x, y) for x in xs] for y in xs])
        for lev in levels:
            for pts in contour_grid(xs, xs, F, lev):
                c.path(pts, color="muted", width=style.CTRL)
        for p in NB:
            c.segment((0, 0), p, color="ink", width=style.CONSTR)
        c.point((0, 0), r=2.0, color="accent")
        for p, s in zip(NB, signs):
            c.point(p, r=1.8)
            c.label(p, "+" if s == "+" else "-", pos={(1, 0): "above right", (-1, 0): "above left",
                                                    (0, 1): "above right", (0, -1): "below right"}[p], halo=True)
        c.label((0.5, 0), "h", pos="below", gap=3, halo=True)
    a.caption = "a top"
    b.caption = "a saddle"

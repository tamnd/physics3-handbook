"""F3, Chapter 6, fig:dvc-hill. The gradient arrows and the Laplacian of the round hill, ex:dvc-hill.

h = h0 exp(-r^2/w^2) with h0 = 120 m and w = 400 m. (a) Contours every 20 m from 20 m to 100 m and the arrows of grad h
on a grid (length in proportion to the slope; slopes under 0.02, and the one point beside the label, left out),
pointing up the slope; the dashed circle r = w, where the Laplacian
changes sign. (b) The Laplacian (4 h0/w^2)(r^2/w^2 - 1) exp(-r^2/w^2) along the x axis through the top, in units of
1e-3 1/m: -3.000 at the top, zero at r = w = 400 m, largest, 0.406, at r = w sqrt 2 (asserted).
"""

import math

import numpy as np
from _f3_06 import H0, W, arrow_grid, contour_grid, hill, hill_laplacian

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert abs(hill_laplacian(W)) < 1e-15
assert abs(hill_laplacian(W * math.sqrt(2)) * 1e3 - 0.406) < 5e-4


def grad(x, y):
    h = hill(x, y)
    return np.array([-2 * x / W**2 * h, -2 * y / W**2 * h])


ALT = ("(a) The contour map of a round hill: five circles round its top, and arrows on a grid that point toward the "
       "top. The arrows are short at the top, longest at a middle distance, and short again far out; near the top "
       "they close in on it and far out they spread apart. A dashed circle marks the distance w from the top. (b) A "
       "graph of the Laplacian of the height along a line through the top, from minus 900 to 900 metres: a dip to "
       "minus 3 thousandths per metre at the top, crossing zero at minus 400 and 400 metres, and small positive "
       "humps beyond.")


@figure("f3-06-hill", size=(FULL, 2.3), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def hillfig(a, b):
    R = 900.0
    a.view(-R, R, -R, R)
    xs = np.linspace(-R, R, 181)
    F = np.array([[hill(x, y) for x in xs] for y in xs])
    for lev in (20, 40, 60, 80, 100):
        for pts in contour_grid(xs, xs, F, lev):
            a.path(pts, color="muted", width=style.CTRL)
    g = np.arange(-800.0, 801.0, 160.0)
    arrow_grid(a, grad, g, g, scale=600.0, cap=160.0, least=12.0,
               skip=lambda x, y: math.dist((x, y), (320.0, -320.0)) < 1.0)   # room for the label
    a.circle((0, 0), W, color="accent", width=style.VECTOR, dash="dashed")
    a.label((W * math.cos(math.radians(-45)), W * math.sin(math.radians(-45))), "r = w", pos="below right",
            color="accent", halo=True)
    a.caption = "contours and gradient"

    f = ph.Frame(b, (-900, 900), (-3.2, 0.8), box=(0, 0, 2.8, 1.6))
    f.axes("x", "\\nabla^2 h", "m", "10^{-3}\\ \\mathrm{m^{-1}}", xticks=[-800, -400, 0, 400, 800],
           yticks=[-3, -2, -1, 0], xat=0.0, yat=-900, grid=True)
    f.curve(lambda x: 1e3 * hill_laplacian(abs(x)), -900, 900, n=400)
    for x in (-W, W):
        b.point(f(x, 0), r=1.6, color="accent")
    b.caption = "the Laplacian through the top"

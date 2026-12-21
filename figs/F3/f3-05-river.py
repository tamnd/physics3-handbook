"""F3, Chapter 5, fig:grd-river. The current of a river: arrows and field lines.

(a) The straight river of ex:grd-river, W = 20 m wide, with v = v_max (1 - 4 y^2/W^2) along x and v_max = 1.5 m/s:
arrows on a grid (longest in the middle, zero at the banks, where only a dot is left) between field lines (accent)
at y = -7.5, -5, ..., 7.5 m, straight, parallel and equally spaced. (b) The flow past a round pier of radius a = 2 m in a
wide stream of U = 1 m/s, the flow of an ideal fluid with the stream function psi = U y (1 - a^2/r^2). The field
lines are the lines psi = const at equal steps of psi, so that the same amount of water flows between each pair of
lines: they crowd together beside the pier, where the water is fastest (2U at the sides, asserted), and spread out in
front of it and behind it, where the water slows to rest at two points.
"""

import math

import numpy as np
from _f3_05 import arrow_grid, contour_grid, grad, line_with_arrow

from phb.figlib import FULL, figure, style, tint

W, VMAX = 20.0, 1.5
RA, U = 2.0, 1.0
BOXA = (0.0, 30.0, -10.0, 10.0)
BOXB = (-9.0, 9.0, -6.0, 6.0)


def v_river(x, y):
    return np.array([VMAX * (1 - 4 * y * y / W**2), 0.0])


assert abs(v_river(0, 5.0)[0] - 1.125) < 1e-12


def psi(x, y):
    r2 = x * x + y * y
    return U * y * (1 - RA**2 / max(r2, 1e-9))


def v_pier(x, y):
    # the velocity is (d psi/dy, -d psi/dx)
    g = grad(psi, x, y)
    return np.array([g[1], -g[0]])


assert abs(v_pier(0.0, RA * 1.0001)[0] - 2 * U) < 1e-3          # the water is fastest at the sides of the pier
assert abs(v_pier(-RA * 1.0001, 0.0)[0]) < 1e-3                 # and at rest in front of it

ALT = ("Two views of flowing water from above. (a) A straight river between two banks, flowing to the right. "
       "Arrows on a grid are long in the middle of the river and shorter toward the banks, with dots at the banks. "
       "Coloured field lines run straight along the river, parallel and equally spaced. (b) Water flowing to the "
       "right past a round pier. The coloured field lines are straight and evenly spaced far from the pier, bend "
       "round it, come close together beside it above and below, and spread apart in front of it and behind it.")


def streamlines(c, levels, box):
    x0, x1, y0, y1 = box
    xs = np.linspace(x0, x1, 241)
    ys = np.linspace(y0, y1, 161)
    F = np.array([[psi(x, y) if x * x + y * y > RA**2 else np.nan for x in xs] for y in ys])
    F = np.where(np.isnan(F), 0.0, F)
    for lev in levels:
        for pts in contour_grid(xs, ys, F, lev):
            keep = np.hypot(pts[:, 0], pts[:, 1]) > RA * 1.01
            if keep.sum() > 3:
                pts = pts[keep]
                if pts[-1, 0] < pts[0, 0]:
                    pts = pts[::-1]                 # the water flows to the right
                line_with_arrow(c, pts, color="accent", width=style.VECTOR, at=0.15, head=0.25)


@figure("f3-05-river", size=(FULL, 2.2), panels=2, ratios=(1.25, 1.0), share=False, alt=ALT)
def river(a, b):
    x0, x1, y0, y1 = BOXA
    a.view(x0 - 0.3, x1 + 0.3, y0 - 2.4, y1 + 2.4)
    for yb, side in ((y0, -1), (y1, 1)):
        a.path([(x0, yb + side * 2.2), (x1, yb + side * 2.2), (x1, yb), (x0, yb)], color=None, closed=True,
               fill=tint("ink", 0.8), layer=0)
        a.path([(x0, yb), (x1, yb)], color="ink", width=style.CURVE)
    for yl in np.arange(-7.5, 7.6, 2.5):
        a.path([(x0, yl), (x1, yl)], color="accent", width=style.VECTOR)
        a.path([(x1 - 2.4, yl), (x1 - 0.6, yl)], color="accent", width=style.VECTOR, arrow="->")
    arrow_grid(a, v_river, np.arange(2.0, 26.0, 6.0), np.arange(-8.75, 8.8, 2.5), scale=3.6, cap=6.0,
               centred=False, width=style.VECTOR)
    for xg in np.arange(2.0, 26.0, 6.0):
        for yb in (y0, y1):
            a.point((xg, yb), color="ink", r=1.4)
    a.text((x1 - 1.0, y1 + 1.1), "bank", pos="left", size="footnotesize")
    a.caption = r"a straight river, $W = 20$ m"

    b.view(*BOXB)
    b.circle((0.0, 0.0), RA, color="ink", width=style.CURVE, fill=tint("ink", 0.75))
    streamlines(b, [k * 0.8 for k in range(-6, 7) if k != 0], BOXB)
    b.path([(BOXB[0], 0.0), (-RA, 0.0)], color="accent", width=style.VECTOR)
    b.path([(RA, 0.0), (BOXB[1], 0.0)], color="accent", width=style.VECTOR)
    b.text((0.0, 0.0), "pier", pos="center", size="footnotesize")
    b.caption = "past the pier of a bridge"

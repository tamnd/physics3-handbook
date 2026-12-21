"""F3, Chapter 4, fig:mul-jacobian-cell. A small rectangle of the uv plane and its image, close to a parallelogram.

The map is x = u + 0.15 v^2, y = v + 0.2 sin u, so the lines of constant u are parabolas and the lines of constant v
are waves. (a) The uv grid of step 0.5, with the cell du = dv = 0.5 at (u, v) = (1.5, 1.0) in the accent. (b) The
image grid, the image of the cell (accent tint, its sides computed point by point) and the parallelogram of the edge
vectors a = (dx/du, dy/du) du and b = (dx/dv, dy/dv) dv from the image of the corner (accent arrows). J = dx/du dy/dv
- dx/dv dy/du = 1 - 0.06 v cos u = 0.99576 at the corner; the area of the parallelogram, |a_x b_y - a_y b_x|, is
|J| du dv (asserted), and the area of the curved image differs from it by less than 2 percent (asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint

U0, V0, DU, DV = 1.5, 1.0, 0.5, 0.5
UMAX, VMAX, STEP = 3.0, 2.5, 0.5


def xy(u, v):
    return np.array([u + 0.15 * v ** 2, v + 0.2 * math.sin(u)])


def jac(u, v):
    """The four partial derivatives: (dx/du, dy/du), (dx/dv, dy/dv)."""
    return np.array([1.0, 0.2 * math.cos(u)]), np.array([0.3 * v, 1.0])


def boundary(n=40):
    """The edge of the cell in the uv plane, counterclockwise."""
    s = np.linspace(0, 1, n, endpoint=False)
    return np.vstack([np.stack([U0 + DU * s, V0 + 0 * s], 1), np.stack([U0 + DU + 0 * s, V0 + DV * s], 1),
                      np.stack([U0 + DU * (1 - s), V0 + DV + 0 * s], 1), np.stack([U0 + 0 * s, V0 + DV * (1 - s)], 1)])


def shoelace(p):
    return 0.5 * abs(np.dot(p[:, 0], np.roll(p[:, 1], -1)) - np.dot(p[:, 1], np.roll(p[:, 0], -1)))


DXU, DXV = jac(U0, V0)
A, B = DXU * DU, DXV * DV
J = DXU[0] * DXV[1] - DXV[0] * DXU[1]
assert abs(J - (1 - 0.06 * V0 * math.cos(U0))) < 1e-12 and round(J, 5) == 0.99576
assert abs(abs(A[0] * B[1] - A[1] * B[0]) - abs(J) * DU * DV) < 1e-12
IMAGE = np.array([xy(u, v) for u, v in boundary(200)])
assert abs(shoelace(IMAGE) / (abs(J) * DU * DV) - 1) < 0.02
CELL = tint("accent", 0.75)

ALT = ("(a) The u v plane with a square grid of lines u = constant and v = constant. One small rectangle, with the "
       "sides d u and d v, is shaded in the accent colour. (b) The x y plane with the image of the grid: the lines "
       "of constant u are now curved like parabolas, and the lines of constant v are wavy. The image of the "
       "rectangle is a small curved quadrilateral, shaded in the accent colour. From one of its corners two accent "
       "arrows, a and b, span a parallelogram that nearly covers it; its area is the absolute value of J times d u "
       "d v.")


@figure("f3-04-jacobian-cell", size=(FULL, 2.4), panels=2, ratios=(1, 1.3), share=True, alt=ALT)
def cell(a, b):
    us = np.arange(0, UMAX + 1e-9, STEP)
    vs = np.arange(0, VMAX + 1e-9, STEP)
    for u in us:
        a.segment((u, 0), (u, VMAX), color="muted", width=style.CONSTR)
    for v in vs:
        a.segment((0, v), (UMAX, v), color="muted", width=style.CONSTR)
    a.polygon([(U0, V0), (U0 + DU, V0), (U0 + DU, V0 + DV), (U0, V0 + DV)], fill=CELL, color="accent",
              width=style.VECTOR)
    a.arrow((0, 0), (UMAX + 0.45, 0), color="ink", width=style.AXIS, label="u", pos="right")
    a.arrow((0, 0), (0, VMAX + 0.45), color="ink", width=style.AXIS, label="v", pos="above")
    a.label((U0 + DU / 2, V0), "\\mathrm{d}u", pos="below", color="accent", gap=2)
    a.label((U0, V0 + DV / 2), "\\mathrm{d}v", pos="left", color="accent", gap=2)
    a.caption = "the $uv$ plane"

    t = np.linspace(0, 1, 60)
    for u in us:
        b.path(np.array([xy(u, v) for v in VMAX * t]), color="muted", width=style.CONSTR)
    for v in vs:
        b.path(np.array([xy(u, v) for u in UMAX * t]), color="muted", width=style.CONSTR)
    b.path(IMAGE, color=None, closed=True, fill=CELL)
    p = xy(U0, V0)
    b.polygon([p, p + A, p + A + B, p + B], color="accent", width=style.CONSTR)
    b.arrow(p, p + A, color="accent", width=style.VECTOR)
    b.arrow(p, p + B, color="accent", width=style.VECTOR)
    b.label(p + A / 2, "\\mathbf{a}", pos="below", color="accent", gap=2)
    b.label(p + B / 2, "\\mathbf{b}", pos="left", color="accent", gap=2)
    q = p + A + B
    tip = np.array([3.6, 3.0])
    b.segment(q - 0.1 * (A + B), tip, color="accent", width=style.CONSTR)
    b.text(tip, "area $\\lvert J \\rvert\\,\\mathrm{d}u\\,\\mathrm{d}v$", pos="right", color="accent", gap=2)
    b.arrow((0, 0), (4.4, 0), color="ink", width=style.AXIS, label="x", pos="right")
    b.arrow((0, 0), (0, 3.2), color="ink", width=style.AXIS, label="y", pos="above")
    b.caption = "the $xy$ plane"

"""F3, Chapter 8, fig:ith-box-splitter. A square cut into 1, 4, 16 and 64 squares: the sum of their fluxes stays put.

The square 0 <= x, y <= 1 in the plane field F = (x^2, x y), with div F = 3x, is cut into n x n squares of the side
h = 1/n for n = 1, 2, 4 and 8, drawn two by two. The outward flux of a square with the centre x_c is exactly 3 x_c h^2
(asserted against the flux edge by edge by Gauss-Legendre); each square shows it, as 1.500 for n = 1, the exact
0.1875 and 0.5625 for n = 2 and to 3 decimals for n = 4, and for n = 8 the numbers are left out (the squares are too
small for them). For n = 2 and 4 each inner edge carries two short arrows side by side, pointing opposite ways across
it from the edge: the outward normals of the two squares that share it; for n = 8 the inner edges are thin lines.
The outer edge is in the accent. For each n the sum over the squares is 1.5 to 1e-12 (asserted), and the flux out of
the outer edge by quadrature is 1.5 (right edge 1, top 0.5, left and bottom 0, asserted); the note under each panel
prints both.
"""

import numpy as np

from phb.figlib import WIDE, figure, style

NS = (1, 2, 4, 8)
XG, WG = np.polynomial.legendre.leggauss(5)


def F(x, y):
    return np.array([x * x, x * y])


def edge_flux(x0, y0, h):
    """The flux of F out of the square [x0, x0 + h] x [y0, y0 + h], edge by edge, by Gauss-Legendre."""
    s = (XG + 1) / 2 * h
    w = WG / 2 * h
    right = sum(wi * F(x0 + h, y0 + si)[0] for si, wi in zip(s, w))
    left = -sum(wi * F(x0, y0 + si)[0] for si, wi in zip(s, w))
    top = sum(wi * F(x0 + si, y0 + h)[1] for si, wi in zip(s, w))
    bottom = -sum(wi * F(x0 + si, y0)[1] for si, wi in zip(s, w))
    return right, top, left, bottom


for n in NS:
    h = 1.0 / n
    tot = 0.0
    for i in range(n):
        for j in range(n):
            xc = (i + 0.5) * h
            assert abs(sum(edge_flux(i * h, j * h, h)) - 3 * xc * h * h) < 1e-12
            tot += 3 * xc * h * h
    assert abs(tot - 1.5) < 1e-12
R, T, L, B = edge_flux(0.0, 0.0, 1.0)
assert abs(R - 1) < 1e-12 and abs(T - 0.5) < 1e-12 and abs(L) < 1e-12 and abs(B) < 1e-12
assert f"{3 * 0.25 * 0.25:.4f}" == "0.1875" and f"{3 * 0.75 * 0.25:.4f}" == "0.5625"

GAP_X, GAP_Y = 0.42, 0.42                                   # between the panels, in units of the side
ORIGIN = {1: (0.0, 1 + GAP_Y), 2: (1 + GAP_X, 1 + GAP_Y), 4: (0.0, 0.0), 8: (1 + GAP_X, 0.0)}
WORDS = {1: "1 square", 2: "4 squares", 4: "16 squares", 8: "64 squares"}

ALT = ("Four copies of a unit square in a plane field, cut into 1, 4, 16 and 64 equal squares, with the outer edge "
       "in the accent colour. Each square shows its outward flux: 1.500 for the whole square; 0.1875 for the two "
       "left squares and 0.5625 for the two right squares of the second copy; 0.023, 0.070, 0.117 and 0.164 from "
       "the left column to the right column of the third copy; the 64 squares of the last copy are too small for "
       "numbers. The flux grows to the right, as the divergence 3x does. In the second and third copies, each inner "
       "edge carries two small arrows side by side that point opposite ways across it, one for each of the two "
       "squares. Under each copy: the sum of the squares is 1.500, equal to "
       "the flux out through the outer edge, 1.500.")


@figure("f3-08-box-splitter", size=(WIDE, 3.55), alt=ALT)
def box_splitter(c):
    for n in NS:
        ox, oy = ORIGIN[n]
        h = 1.0 / n
        for k in range(1, n):
            c.path([(ox + k * h, oy), (ox + k * h, oy + 1)], color="ink", width=style.CONSTR)
            c.path([(ox, oy + k * h), (ox + 1, oy + k * h)], color="ink", width=style.CONSTR)
        c.path([(ox, oy), (ox + 1, oy), (ox + 1, oy + 1), (ox, oy + 1)], color="accent", width=style.CURVE,
               closed=True)
        if n <= 4:
            for i in range(n):
                for j in range(n):
                    v = 3 * (i + 0.5) * h * h * h
                    txt = f"{v:.4f}" if n == 2 else f"{v:.3f}"
                    c.label((ox + (i + 0.5) * h, oy + (j + 0.5) * h), txt, pos="center")
            a, d = 0.06, 0.018              # the length of an arrow, and half the gap between the two of a pair
            for k in range(1, n):
                for j in range(n):
                    # a vertical edge, low in the squares: the left square's normal +x, the right square's -x
                    xe, ye = ox + k * h, oy + (j + 0.2) * h
                    c.arrow((xe, ye + d), (xe + a, ye + d), color="ink", width=style.CTRL)
                    c.arrow((xe, ye - d), (xe - a, ye - d), color="ink", width=style.CTRL)
                    # a horizontal edge, in the middle: the lower square's normal +y, the upper square's -y
                    xe, ye = ox + (j + 0.5) * h, oy + k * h
                    c.arrow((xe - d, ye), (xe - d, ye + a), color="ink", width=style.CTRL)
                    c.arrow((xe + d, ye), (xe + d, ye - a), color="ink", width=style.CTRL)
        c.text((ox + 0.5, oy - 0.03), f"{WORDS[n]}: sum $= 1.500$", pos="below", gap=1)
        c.text((ox + 0.5, oy - 0.17), "flux out of the edge $= 1.500$", pos="below", gap=1, color="accent")

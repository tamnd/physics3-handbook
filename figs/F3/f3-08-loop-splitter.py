"""F3, Chapter 8, fig:ith-loop-splitter. A square cut into 1, 4, 16 and 64 small loops, each run counterclockwise.

The square 0 <= x, y <= 1 lies in the plane field F = (-y + 0.3 x^2, x), whose curl dF_y/dx - dF_x/dy is 2 everywhere.
The four panels cut it into n x n small squares of side h = 1/n, n = 1, 2, 4 and 8. For n = 1 and 2 each small loop
is drawn a little inside its square with an arrow in the middle of each edge; for n = 4 the loops run on the lines of
the grid, with a half arrow inside each square near the end of each edge. So in the panels of 4 and 16 squares each
inner edge carries two arrows that point opposite ways (ink), and the arrows on the outer edge are in the accent. The
panel of 64 squares shows only the grid and the accent outer edge, with no arrows and no numbers. The circulation of
each small square, the line integral around it by Gauss-Legendre quadrature, is 2 h^2 to 1e-12 (asserted): 2.000,
0.500 and 1/8 are printed in the squares for n = 1, 2 and 4 (0.125 is too wide for a square of n = 4 at 9 pt, and
0.031 for n = 8 is left out). Under each panel, the
sum of the small circulations, 2.000, which is the circulation around the outer edge, 2 times the area of the square
(asserted by quadrature along the four outer edges).
"""

import numpy as np

from phb.figlib import figure, style, tint

XG, WG = np.polynomial.legendre.leggauss(6)
NS = (1, 2, 4, 8)


def F(x, y):
    return np.array([-y + 0.3 * x ** 2, x])


def edge(p, q):
    """The line integral of F along the straight edge from p to q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    pts = p + np.outer((XG + 1) / 2, q - p)
    return float(sum(w / 2 * F(*pt) @ (q - p) for w, pt in zip(WG, pts)))


def circulation(x0, y0, h):
    """The circulation of F counterclockwise around the square with the corner (x0, y0) and the side h."""
    c = [(x0, y0), (x0 + h, y0), (x0 + h, y0 + h), (x0, y0 + h)]
    return sum(edge(c[i], c[(i + 1) % 4]) for i in range(4))


OUTER = circulation(0.0, 0.0, 1.0)
assert abs(OUTER - 2.0) < 1e-12
assert 2 * 0.25 ** 2 == 1 / 8
SUMS = {}
for n in NS:
    h = 1.0 / n
    cs = [circulation(i * h, j * h, h) for i in range(n) for j in range(n)]
    assert max(abs(v - 2 * h * h) for v in cs) < 1e-12
    SUMS[n] = sum(cs)
    assert abs(SUMS[n] - OUTER) < 1e-12

ALT = ("Four copies of a unit square in a plane field. (a) The whole square as one loop, run counterclockwise, with "
       "the accent edge and the circulation 2.000. (b) The square cut into 4 small squares, each with "
       "counterclockwise arrows and the circulation 0.500. (c) 16 small squares, each 1/8. (d) 64 small squares "
       "drawn as a fine grid with no arrows or numbers. In (b) and (c), on each inner edge two arrows of "
       "neighbouring squares point opposite ways; the edge of the whole square and its arrows are in the accent. "
       "Under each panel the sum of the small circulations is 2.000, the circulation around the outer edge.")


def head(c, tip, d, length, color):
    """A small filled arrowhead with its tip at `tip`, pointing along the unit vector d."""
    n = np.array([-d[1], d[0]])
    base = tip - length * d
    c.polygon([tip, base + 0.42 * length * n, base - 0.42 * length * n], fill=color, color=color,
              width=style.GRID)


def harpoon(c, tip, d, length, color):
    """A half arrowhead with its tip on an edge at `tip`, pointing along the unit vector d, on its left side."""
    base = tip - length * d
    c.polygon([tip, base, base + 0.5 * length * np.array([-d[1], d[0]])], fill=color, color=color,
              width=style.GRID)


def panel(c, n):
    """n = 1, 2: each loop drawn a little inside its square with an arrow in the middle of each edge. n = 4: the
    loops on the lines of the grid, with a half arrow inside the square near the end of each edge, so that the two
    runs of an inner edge sit on its two sides. n = 8: the grid alone."""
    h = 1.0 / n
    words = "square" if n == 1 else "squares"
    c.caption = f"${n * n}$ {words}, sum ${SUMS[n]:.3f}$"
    c.view(-0.02, 1.02, -0.02, 1.02)
    c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], fill=tint("ink", 0.93), color=None, layer=0)
    if n > 2:
        for k in range(1, n):
            c.segment((k * h, 0), (k * h, 1), color="ink", width=style.CONSTR)
            c.segment((0, k * h), (1, k * h), color="ink", width=style.CONSTR)
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="accent", width=style.CURVE)
    if n == 8:
        return
    g, L = (0.03, 0.055) if n <= 2 else (0.0, 0.045)
    for i in range(n):
        for j in range(n):
            x0, y0 = i * h, j * h
            pts = np.array([(x0 + g, y0 + g), (x0 + h - g, y0 + g), (x0 + h - g, y0 + h - g), (x0 + g, y0 + h - g)])
            outer = [j == 0, i == n - 1, j == n - 1, i == 0]          # bottom, right, top, left
            for k in range(4):
                p, q = pts[k], pts[(k + 1) % 4]
                col = "accent" if outer[k] else "ink"
                d = (q - p) / np.linalg.norm(q - p)
                if n <= 2:
                    c.segment(p, q, color=col, width=style.CURVE if outer[k] else style.VECTOR)
                    head(c, 0.5 * (p + q) + 0.5 * L * d, d, L, col)
                else:
                    harpoon(c, p + 0.8 * (q - p) + 0.5 * L * d, d, L, col)
            num = "1/8" if n == 4 else f"{2 * h * h:.3f}"
            c.label((x0 + h / 2, y0 + h / 2), num, pos="center", size="footnotesize")


@figure("f3-08-loop-splitter", size=(4.2, 3.6), panels=4, cols=2, share=True, alt=ALT)
def loop_splitter(a, b, c, d):
    for cv, n in zip((a, b, c, d), NS):
        panel(cv, n)
    a.text((0.5, 0.72), "circulation", pos="center", size="footnotesize")
    a.text((0.5, 0.62), "around the edge", pos="center", size="footnotesize")

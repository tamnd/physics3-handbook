"""F5, Chapter 8, fig:lin-hilbert. The digits lost in solving H x = H 1, against the upper estimate log10 kappa.

For the Hilbert matrices of size N = 2 to 13, as Example_hilbert of linsolve_test.go (solve, cond and hilbert of
_f5_08): hollow squares give log10 kappa_inf, from 1.4 to 17.7, and dots the digits lost, 16 + log10 of the largest
error of x against the exact answer 1, from 0.8 to 16.6. Every dot lies below its square, by 0.6 to 2.2 digits. The
dashed line at 16 marks all the digits of a float64. The triangles are the reduced DC matrix of the 14-bus grid,
which has 13 unknowns: hollow at log10 kappa_inf = log10 180 = 2.26, filled at the 0.87 digits that the float64
solve loses against the exact solution of the same stored matrix, computed with fractions.
"""

import math
from fractions import Fraction

from _f5_08 import cond, dc_matrix, hilbert, mat_vec, read_grid, reduce, solve

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ROWS = []
for n in range(2, 14):
    h = hilbert(n)
    b = mat_vec(h, [1.0] * n)
    x = solve(h, b)
    err = max(abs(v - 1) for v in x)
    ROWS.append((n, math.log10(cond(h)), 16 + math.log10(max(err, 1e-16))))
assert [f"{k:.1f}" for _, k, _ in ROWS] == ["1.4", "2.9", "4.5", "6.0", "7.5", "9.0", "10.5", "12.0", "13.5",
                                            "15.1", "16.6", "17.7"]
assert [f"{d:.1f}" for _, _, d in ROWS] == ["0.8", "2.0", "3.8", "3.8", "6.7", "8.4", "9.6", "11.3", "12.5",
                                            "14.0", "15.6", "16.6"]


def exact_solve(a, b):
    """Elimination in exact fractions of the stored float64 numbers."""
    n = len(b)
    m = [[Fraction(v) for v in row] for row in a]
    x = [Fraction(v) for v in b]
    for k in range(n):
        p = next(i for i in range(k, n) if m[i][k] != 0)
        m[k], m[p], x[k], x[p] = m[p], m[k], x[p], x[k]
        for i in range(k + 1, n):
            l = m[i][k] / m[k][k]
            for j in range(k, n):
                m[i][j] -= l * m[k][j]
            x[i] -= l * x[k]
    for i in range(n - 1, -1, -1):
        x[i] = (x[i] - sum(m[i][j] * x[j] for j in range(i + 1, n))) / m[i][i]
    return x


BR, P, _, _ = read_grid()
B = reduce(dc_matrix(14, BR))
KG = cond(B)
TH = solve(B, P[1:])
EX = exact_solve(B, P[1:])
REL = float(max(abs(Fraction(t) - e) for t, e in zip(TH, EX)) / max(abs(e) for e in EX))
LOSTG = 16 + math.log10(REL)
assert f"{KG:.0f}" == "180" and f"{REL:.1e}" == "7.4e-16" and f"{LOSTG:.2f}" == "0.87"

ALT = ("A plot with the size N across from 2 to 13 and the digits lost up from 0 to 18. Hollow squares rise "
       "along a straight line from about 1.4 at N = 2 to about 17.7 at N = 13, and a dot sits under each square,"
       " a little lower, rising from about 0.8 to about 16.6. Two lines of text at the upper left read squares: "
       "log10 kappa and dots: digits lost. A dashed horizontal line at 16 is labelled all 16 digits; the last "
       "two squares and the last dot lie above it. At N = 13 there are also two accent triangles near the "
       "bottom, a hollow one at about 2.3 and a filled one at about 0.9, labelled grid.")


def triangle(c, p, filled):
    x, y = p
    s = 0.075
    c.polygon([(x - s, y - 0.8 * s), (x + s, y - 0.8 * s), (x, y + 1.0 * s)], fill="accent" if filled else None,
              color="accent", width=style.VECTOR)


@figure("f5-08-hilbert", size=(FULL, 2.4), alt=ALT)
def hilbert_fig(c):
    g = ph.Frame(c, (1.5, 13.5), (0, 18), box=(0, 0, 4.2, 2.0))
    g.axes("N", "\\text{digits lost}", "", "", xticks=list(range(2, 14)), yticks=[0, 4, 8, 12, 16], grid=False)
    c.segment(g(1.5, 16), g(13.5, 16), color="muted", width=style.CTRL, dash="dashed")
    c.text(g(2.0, 16), "all 16 digits", pos="above right", color="mutedtext")
    for n, k, d in ROWS:
        x, y = g(n, k)
        s = 0.045
        c.polygon([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], color="ink", width=style.VECTOR)
        g.point(n, d, r=1.9)
    triangle(c, g(13, math.log10(KG)), False)
    triangle(c, g(13, LOSTG), True)
    c.text(g(13, 3.2), "grid", pos="above", color="accent")
    c.label(g(1.9, 13.2), "\\text{squares: } \\log_{10}\\kappa_\\infty", pos="right")
    c.label(g(1.9, 11.2), "\\text{dots: digits lost}", pos="right")

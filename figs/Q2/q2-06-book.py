"""Q2, Chapter 6, fig:cmt-book. A book after a turn on the table and a tip towards the reader, in both orders.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_06 import mul, near  # noqa: E402

T = [[0, -1, 0], [1, 0, 0], [0, 0, 1]]      # quarter turn on the table: right goes to the far side
K = [[1, 0, 0], [0, 0, -1], [0, 1, 0]]      # the far edge goes up, and the cover looks at the reader
ONE = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
W, L, D = 0.5, 0.7, 0.14                    # half the width, the length and the thickness
assert mul(K, T) != mul(T, K) and near(mul(T, K)[0][2], 1, 9) and near(mul(K, T)[1][2], -1, 9)
ALT = ("Two rows of a book in three positions. The book first lies on the table with the grey cover up. Picture a: after the "
       "turn it still lies, with its spine towards the reader, and after the tip it stands on its spine and shows the "
       "cover to the reader. Picture b: after the tip it stands on its short edge with the cover to the reader, and after "
       "the turn the cover looks to the right.")


def put(m, p, x0):
    x, y, z = (sum(a * b for a, b in zip(r, p)) for r in m)
    low = min(sum(m[2][i] * s[i] for i in range(3)) for s in [(a * W, b * L, c * D) for a in (1, -1) for b in (1, -1) for c in (1, -1)])
    return x0 + x + 0.45 * y, z - low + 0.32 * y


def book(c, m, x0):
    size = (W, L, D)
    for k in range(3):
        for s in (1, -1):
            n = [m[i][k] * s for i in range(3)]
            if not (n[1] < -0.5 or n[0] > 0.5 or n[2] > 0.5):
                continue
            i, j = [q for q in range(3) if q != k]
            pts = []
            for u, v in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
                p = [0, 0, 0]
                p[k], p[i], p[j] = s * size[k], u * size[i], v * size[j]
                pts.append(put(m, p, x0))
            cover = k == 2 and s == 1
            spine = k == 0 and s == -1
            c.region(pts, color="muted", k=0.62 if cover else 0.35 if spine else 0.94, edge="ink")
            if cover:
                for y, w in ((0.32, 0.28), (0.16, 0.2)):
                    c.segment(put(m, (-w, y, D), x0), put(m, (w, y, D), x0), color="ink", width=style.VECTOR)
                c.point(put(m, (-0.36, 0.55, D), x0), color="accent", r=2.4)


def way(c, first, second, names):
    for x, m in ((0, ONE), (2.6, first), (5.2, mul(second, first))):
        book(c, m, x)
    for x, n in ((0.95, names[0]), (3.6, names[1])):
        c.arrow((x, 0.55), (x + 0.6, 0.55), color="accent", width=style.VECTOR)
        c.label((x + 0.3, 0.55), n, pos="above", size="footnotesize", gap=4)
    c.view(-1.0, 6.2, -0.35, 1.7)


@figure("q2-06-book", size=(FULL, 1.55), panels=2, share=True, alt=ALT)
def turns(a, b):
    way(a, T, K, "TK")
    way(b, K, T, "KT")
    a.caption, b.caption = "first the turn", "first the tip"

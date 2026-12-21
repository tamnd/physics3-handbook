"""F3, Chapter 8, fig:ith-two-loops. Two small loops that share an edge: the shared edge cancels.

Two equal unit squares side by side, the left one on 0 <= x <= 1 and the right one on 1 <= x <= 2, each run
counterclockwise; each loop is drawn a little inside its square, with an arrow in the middle of each edge. On the
shared edge x = 1 the left loop runs up and the right loop runs down (accent). For the sample field
F = (-y + 0.3 x^2, x) of fig:ith-loop-splitter the program finds the line integral along each edge by Gauss-Legendre
quadrature: the two runs of the shared edge are equal and opposite, and the sum of the two circulations (2 + 2) is the
circulation 4 around the outer edge of the 2 x 1 rectangle (asserted to 1e-12).
"""

import numpy as np

from phb.figlib import figure, style, tint

XG, WG = np.polynomial.legendre.leggauss(6)
GAP = 0.07


def F(x, y):
    return np.array([-y + 0.3 * x ** 2, x])


def edge(p, q):
    """The line integral of F along the straight edge from p to q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    t = (XG + 1) / 2
    pts = p + np.outer(t, q - p)
    return float(sum(w / 2 * F(*pt) @ (q - p) for w, pt in zip(WG, pts)))


def loop(corners):
    return sum(edge(corners[i], corners[(i + 1) % len(corners)]) for i in range(len(corners)))


LEFT = [(0, 0), (1, 0), (1, 1), (0, 1)]
RIGHT = [(1, 0), (2, 0), (2, 1), (1, 1)]
UP, DOWN = edge((1, 0), (1, 1)), edge((1, 1), (1, 0))
assert abs(UP + DOWN) < 1e-12
assert abs(loop(LEFT) + loop(RIGHT) - loop([(0, 0), (2, 0), (2, 1), (0, 1)])) < 1e-12
assert abs(loop(LEFT) - 2) < 1e-12 and abs(loop(RIGHT) - 2) < 1e-12

ALT = ("Two equal squares side by side that share their middle vertical edge. Each square has arrows on its four "
       "edges that run counterclockwise. On the shared edge the left square's arrow points up and the right "
       "square's arrow points down, both in the accent, side by side. A label under the shared edge says that it "
       "cancels; what is left is the path around the outer edge of the pair.")


def run(c, corners, shared, color_shared="accent"):
    """The loop through the corners, drawn GAP inside its square, with an arrow in the middle of each edge."""
    ctr = np.mean(np.asarray(corners, float), axis=0)
    pts = [np.asarray(p, float) + GAP * np.sign(ctr - np.asarray(p, float)) for p in corners]
    for i in range(4):
        p, q = pts[i], pts[(i + 1) % 4]
        col = color_shared if i == shared else "ink"
        w = style.CURVE if i == shared else style.VECTOR
        c.arrow(p, 0.5 * (p + q) + 0.06 * (q - p) / np.linalg.norm(q - p), color=col, width=w)
        c.segment(0.5 * (p + q), q, color=col, width=w)


@figure("f3-08-two-loops", size=(3.4, 2.0), alt=ALT)
def two_loops(c):
    for sq in (LEFT, RIGHT):
        c.polygon(sq, fill=tint("ink", 0.92), color="light", width=style.CONSTR, layer=0)
    run(c, LEFT, 1)
    run(c, RIGHT, 3)
    c.label((0.5, 0.5), "C_1", pos="center")
    c.label((1.5, 0.5), "C_2", pos="center")
    c.text((1.0, -0.02), "shared edge cancels", pos="below", size="footnotesize", gap=4)

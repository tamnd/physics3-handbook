"""F3, Chapter 2, fig:ser-sin-taylor. sin x and its Taylor polynomials of order 1, 3, 5 and 7 (still of taylor-terms).

sin x (solid, ink) for x from -2 pi to 2 pi, and the polynomials of @eq:ser-sin of order 1, 3, 5 and 7 (dashed, in the
series colours 1 to 4 with four dash patterns), cut at y = -3 and 3. Each leaves the band |y| <= 3 farther out than
the one before, at x = 3.00, 3.37, 4.25 and 4.57 (asserted), and each new term makes the error at x = 2 smaller
(asserted). The moving figure interactive/taylor-terms adds terms up to order 15.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

YL = 3.0
TAU = 2 * math.pi


def taylor_sin(x, n: int):
    """The Taylor polynomial of sin about 0 of order n (n odd)."""
    x = np.asarray(x, float)
    return sum((-1) ** k * x ** (2 * k + 1) / math.factorial(2 * k + 1) for k in range((n + 1) // 2))


def pieces(xs, ys, lo: float, hi: float) -> list[np.ndarray]:
    """The parts of the polyline (xs, ys) inside lo <= y <= hi, cut where it crosses lo or hi."""
    out, cur = [], []
    for i in range(len(xs)):
        if lo <= ys[i] <= hi:
            if not cur and i > 0:
                b = hi if ys[i - 1] > hi else lo
                s = (b - ys[i - 1]) / (ys[i] - ys[i - 1])
                cur.append((xs[i - 1] + s * (xs[i] - xs[i - 1]), b))
            cur.append((xs[i], ys[i]))
        elif cur:
            b = hi if ys[i] > hi else lo
            s = (b - ys[i - 1]) / (ys[i] - ys[i - 1])
            cur.append((xs[i - 1] + s * (xs[i] - xs[i - 1]), b))
            out.append(np.array(cur))
            cur = []
    if len(cur) > 1:
        out.append(np.array(cur))
    return out


XS = np.linspace(-TAU, TAU, 1601)
ORDERS = (1, 3, 5, 7)
COLS = ("series1", "series2", "series3", "series4")
DASHES = ("dashed", "densely dashed", "dash dot", "dash pattern=on 4pt off 1.5pt on 1pt off 1.5pt")
EXIT = []                                   # where each polynomial first leaves |y| <= 3 for x > 0
for n in ORDERS:
    lo, hi = 0.0, TAU
    while hi - lo > 1e-9:
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if np.all(np.abs(taylor_sin(np.linspace(0, mid, 2001), n)) <= YL) else (lo, mid)
    EXIT.append((hi, float(np.sign(taylor_sin(hi + 1e-6, n)))))
assert [round(x, 2) for x, _ in EXIT] == [3.00, 3.37, 4.25, 4.57] and [s for _, s in EXIT] == [1, -1, 1, -1]
ERR2 = [abs(taylor_sin(2.0, n) - math.sin(2.0)) for n in ORDERS]
assert all(a > b for a, b in zip(ERR2, ERR2[1:], strict=False))

ALT = ("A graph of sin x for x from minus 2 pi to 2 pi, a solid wave between minus 1 and 1, and four dashed curves "
       "through the origin. The line of order 1 leaves the graph at x = 3. The cubic, order 3, follows the wave to "
       "about x = 1.5 and then falls away, out of the bottom near x = 3.4. The polynomial of order 5 follows it to "
       "about x = 2.5 and leaves at the top near 4.2, and the one of order 7 follows it to about x = 3.5 and leaves at "
       "the bottom near 4.6. The left half is the same, turned over through the origin.")


@figure("f3-02-sin-taylor", size=(FULL, 2.6), alt=ALT)
def sin_taylor(c):
    f = ph.Frame(c, (-TAU, TAU), (-YL, YL), box=(0, 0, 10.6, 4.9))
    f.axes("x", "y", xticks=[-TAU, -math.pi, 0, math.pi, TAU],
           xticklabels=["-2\\pi", "-\\pi", "0", "\\pi", "2\\pi"], yticks=[-3, -2, -1, 0, 1, 2, 3])
    f.curve((XS, np.sin(XS)), color="ink")
    for n, col, dash, (xe, s) in zip(ORDERS, COLS, DASHES, EXIT, strict=True):
        for piece in pieces(XS, taylor_sin(XS, n), -YL, YL):
            f.curve((piece[:, 0], piece[:, 1]), color=col, width=style.VECTOR, dash=dash)
        if s > 0:
            c.label(f(xe, YL), f"n = {n}", pos="above", color=col, gap=2)
        else:
            c.label(f(xe + (0.03 if n == 7 else -0.07), -YL + 0.25), f"n = {n}", pos="right" if n == 7 else "left",
                    color=col, gap=2)
    c.label(f(-math.pi / 2, -1), "\\sin x", pos="below", gap=3)

"""F3, Chapter 2, fig:ser-best-polynomial. cos x and its Taylor polynomials of order 0, 2 and 4.

cos x (solid, ink) for x from -3 to 3, and the polynomials 1, 1 - x^2/2 and 1 - x^2/2 + x^4/24 (dashed, in the series
colours 1, 2 and 3 with three dash patterns), cut at y = -1.5 and 1.5. The polynomials are summed from the terms of
@eq:ser-cos. The text says the parabola is good to about x = 0.5 and the quartic to about x = 1: there their errors
are 0.0026 and 0.0014, both between 0.001 and 0.003 (asserted), while the constant is off by 0.12 at x = 0.5.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

YL = 1.5


def taylor_cos(x, n: int):
    """The Taylor polynomial of cos about 0 of order n."""
    return sum((-1) ** k * np.asarray(x, float) ** (2 * k) / math.factorial(2 * k) for k in range(n // 2 + 1))


E2, E4 = abs(math.cos(0.5) - taylor_cos(0.5, 2)), abs(math.cos(1.0) - taylor_cos(1.0, 4))
assert round(E2, 4) == 0.0026 and round(E4, 4) == 0.0014 and 0.001 < E2 < 0.003 and 0.001 < E4 < 0.003
assert round(1 - math.cos(0.5), 2) == 0.12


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


ORDERS = ((0, "series1", "dashed", 2.55, "above"), (2, "series2", "densely dashed", 1.45, "left"),
          (4, "series3", "dash dot", 2.75, "below right"))

ALT = ("A graph of cos x for x from minus 3 to 3, a solid wave with its crest of 1 at x = 0, and three dashed curves "
       "through the same crest. The constant line at 1, order 0, touches the curve only at x = 0. The parabola, "
       "order 2, follows the curve to about x = plus or minus 0.5 and then falls away below it, out of the graph. "
       "The quartic, order 4, follows the curve to about x = plus or minus 1, and then bends up again.")


@figure("f3-02-best-polynomial", size=(4.4, 2.7), alt=ALT)
def best(c):
    f = ph.Frame(c, (-3, 3), (-YL, YL), box=(0, 0, 7.4, 4.6))
    f.axes("x", "y", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[-1.5, -1, -0.5, 0, 0.5, 1, 1.5],
           yticklabels=["-1.5", "-1", "", "0", "", "1", "1.5"])
    xs = np.linspace(-3, 3, 601)
    f.curve((xs, np.cos(xs)), color="ink")
    for n, col, dash, x, pos in ORDERS:
        for piece in pieces(xs, taylor_cos(xs, n), -YL, YL):
            f.curve((piece[:, 0], piece[:, 1]), color=col, width=style.VECTOR, dash=dash)
        c.label(f(x, float(taylor_cos(x, n))), f"n = {n}", pos=pos, color=col, gap=2)
    c.label(f(-2.3, math.cos(-2.3)), "\\cos x", pos="below right", gap=3)

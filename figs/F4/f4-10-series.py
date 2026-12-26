"""F4, Chapter 10, fig:bsl-series. The power series of J_0, eq:bsl-series with n = 0.

(a) J_0 from x = 0 to 12 (accent, jn() of _f4_10) and the sums of its first 2, 4 and 8 terms (dashed ink), each cut
where it leaves the frame at |y| = 1.5. The sum of 8 terms follows J_0 to within 0.01 up to x = 5.7 (asserted from 5.5
to 6); the sums of 2 and 4 terms leave earlier. Each sum is labelled with its number of terms, left of where it
crosses y = -1.
(b) The size of the terms (x/2)^(2j)/(j!)^2 for j = 0 to 8 on a log scale, at x = 1 (accent dots) and x = 8 (ink
dots), joined by thin lines. At x = 8 the largest are j = 3 and 4, both 113.8 (asserted).
"""

import math

import numpy as np
from _f4_10 import jn

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.linspace(0, 12, 601)
J0 = jn(0, X)


def partial(m, x):
    return sum((-1) ** j * (x / 2) ** (2 * j) / math.factorial(j) ** 2 for j in range(m))


cut = float(X[np.argmax(np.abs(partial(8, X) - J0) >= 0.01)])
assert 5.5 < cut < 6.0
TERMS = {x: [(x / 2) ** (2 * j) / math.factorial(j) ** 2 for j in range(9)] for x in (1, 8)}
assert round(TERMS[8][3], 1) == 113.8 and round(TERMS[8][4], 1) == 113.8

ALT = ("(a) The curve of J0 from 0 to 12, highlighted, starting at 1 and swinging with a shrinking height, and three "
       "dashed sums of 2, 4 and 8 terms of its series. Each follows the curve for a while and then shoots off the "
       "frame: the sum of 2 terms leaves near x = 3.2, the sum of 4 near x = 4.7, the sum of 8 near x = 7.9. (b) The "
       "sizes of the terms on a log scale against their number from 0 to 8: at x = 1 they fall steadily to below "
       "10 to the -14; at x = 8 they first rise to about 114 at terms 3 and 4 and then fall.")


def clipped(m):
    y = partial(m, X)
    keep = np.abs(y) <= 1.5
    idx = np.argmax(~keep[1:]) + 1 if not keep.all() else len(X)
    return X[:idx], y[:idx]


@figure("f4-10-series", size=(FULL, 1.9), panels=2, share=False, ratios=(1.35, 1), alt=ALT)
def series(a, b):
    f = ph.Frame(a, (0, 12), (-1.5, 1.5), box=(0, 0, 3.0, 1.7))
    f.axes("x", "", "", "", xticks=[0, 4, 8, 12], yticks=[-1, 0, 1], grid=False, xat=-1.5)
    a.path([f(0, 0), f(12, 0)], color="light", width=style.GRID)
    f.curve((X, J0), color="accent")
    a.label(f(1.2, float(jn(0, 1.2))), "J_0", pos="above right", size="small", gap=2, color="accent")
    for m in (2, 4, 8):
        xs, ys = clipped(m)
        f.curve((xs, ys), color="ink", width=style.VECTOR, dash="dashed")
        k = int(np.argmax(ys < -1.0))
        a.label(f(xs[k], -1.0), str(m), pos="left", size="small", gap=2)
    a.caption = "the sums"

    g = ph.Frame(b, (0, 8), (-15, 3), box=(0, 0, 2.4, 1.7))
    g.axes("j", "", "", "", xticks=[0, 2, 4, 6, 8], yticks=[-12, -8, -4, 0],
           yticklabels=["10^{-12}", "10^{-8}", "10^{-4}", "1"], grid=True)
    for x, col in ((1, "accent"), (8, "ink")):
        ys = [math.log10(t) for t in TERMS[x]]
        g.curve((list(range(9)), ys), color=col, width=style.CONSTR)
        for j, y in enumerate(ys):
            g.point(j, y, color=col, r=1.5)
    b.label(g(4, math.log10(TERMS[1][4])), "x = 1", pos="below left", size="small", gap=3, color="accent")
    b.label(g(4, math.log10(TERMS[8][4])), "x = 8", pos="above", size="small", gap=3)
    b.caption = "the terms"

"""F4, Chapter 7, fig:sep-sign. Which shapes X(x) can vanish at both ends of the rod, for the three signs of the
separation constant.

On 0 <= x <= 1 (x in units of L). (a) X'' = k^2 X with k = 3: the curves cosh(k x) - 1.2, sinh(k x)/sinh(k),
e^{-k x} and -cosh(k (x - 0.5))/cosh(k/2); each crosses zero at most once (counted). (b) X'' = 0: the lines 1 - x,
0.5 x and 0, and only X = 0 passes through both end points. (c) X'' = -k^2 X: sin(n pi x) for n = 1 (accent), 2 and 3,
which vanish at both ends.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.linspace(0, 1, 801)
K = 3.0
EXPS = [np.cosh(K * X) / math.cosh(K) * 1.0 - 0.3, np.sinh(K * X) / math.sinh(K), np.exp(-K * X) - 0.15,
        -np.cosh(K * (X - 0.5)) / math.cosh(K / 2)]
for y in EXPS:
    assert int(np.sum(np.diff(np.sign(y[1:])) != 0)) <= 1
LINES = [1 - X, 0.8 * X, 0 * X]

ALT = ("Three small plots of shapes along a rod from one end to the other, with dots marking zero at both ends. (a) "
       "Exponential curves, which rise or fall steadily; each crosses the zero line at most once, so none is zero at "
       "both ends. (b) Straight lines; only the flat line along zero passes through both end dots. (c) Three sine "
       "curves with one, two and three half-waves (the first highlighted), each zero at both ends.")


@figure("f4-07-sign", size=(FULL, 1.55), panels=3, share=False, alt=ALT)
def sign(a, b, c):
    for p, ys in ((a, EXPS), (b, LINES), (c, None)):
        f = ph.Frame(p, (0, 1), (-1.1, 1.1), box=(0, 0, 1.6, 1.25))
        f.axes("x", "X", xticks=[1], xticklabels=["L"], yticks=[], grid=False, xat=0.0)
        if ys is None:
            for n in (3, 2, 1):
                f.curve((X, np.sin(n * math.pi * X)), color="accent" if n == 1 else "ink",
                        width=style.CURVE if n == 1 else style.VECTOR)
        else:
            for k, y in enumerate(ys):
                f.curve((X, y), color="accent" if (ys is LINES and k == 2) else "ink",
                        width=style.CURVE if (ys is LINES and k == 2) else style.VECTOR)
        f.point(0, 0, r=1.8)
        f.point(1, 0, r=1.8)
    a.caption = "positive"
    b.caption = "zero"
    c.caption = "negative"

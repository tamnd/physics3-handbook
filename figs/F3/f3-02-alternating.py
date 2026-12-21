"""F3, Chapter 2, fig:ser-alternating. The partial sums of x - x^2/2 + x^3/3 - ... at x = 0.5.

The sums S_N for N = 1 to 10 terms, as dots joined by a thin line, with grey bars from each sum to the limit
ln 1.5 = 0.405465 (accent line). The first sums are 0.5, 0.375, 0.416667, 0.401042, 0.407292 and 0.404688
(asserted). They step above and below the limit, each step shorter than the one before, and each error is less than
the next term x^(N+1)/(N+1) and has its sign (asserted). The text's count of 15 terms before the next term falls below
1e-6 is asserted too.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

X = 0.5
NS = np.arange(1, 11)
TERMS = np.array([(-1) ** (n + 1) * X ** n / n for n in range(1, 12)])
SUMS = np.cumsum(TERMS)[:10]
LIM = math.log(1 + X)

assert round(LIM, 6) == 0.405465
assert np.allclose(SUMS[:6], [0.5, 0.375, 0.416667, 0.401042, 0.407292, 0.404688], atol=5e-7)
assert np.all(np.abs(SUMS - LIM) < np.abs(TERMS[1:11]))
assert np.all(np.sign(LIM - SUMS) == np.sign(TERMS[1:11]))
assert np.all(np.diff(np.abs(SUMS - LIM)) < 0)
assert X ** 15 / 15 >= 1e-6 > X ** 16 / 16 and round(X ** 16 / 16 * 1e7, 1) == 9.5

ALT = ("A graph of the partial sums of the series of the logarithm of 1 + x at x = 0.5, against the number of terms "
       "from 1 to 10. The dots, joined by a thin line, zigzag: 0.5, then 0.375, then 0.417, then 0.401, and so on, "
       "above and below a horizontal line at ln 1.5 = 0.405465. A grey bar joins each dot to the line, and the bars "
       "get shorter at each step.")


@figure("f3-02-alternating", size=(4.5, 2.6), alt=ALT)
def alternating(c):
    f = ph.Frame(c, (0.5, 10.5), (0.36, 0.52), box=(0, 0, 3.6, 2.4))
    f.axes("N", "S_N", xticks=list(range(1, 11)), yticks=[0.38, 0.40, 0.42, 0.44, 0.46, 0.48, 0.50], grid=False)
    for n, s in zip(NS, SUMS, strict=True):
        c.segment(f(n, LIM), f(n, s), color="light", width=3.0, layer=0)
    c.segment(f(0.5, LIM), f(10.5, LIM), color="accent", width=style.VECTOR)
    c.label(f(10.5, LIM), "\\ln 1.5 = 0.405465", pos="right", color="accent", gap=3)
    f.curve((NS, SUMS), color="muted", width=style.CONSTR)
    for n, s in zip(NS, SUMS, strict=True):
        f.point(n, s, r=2.0)

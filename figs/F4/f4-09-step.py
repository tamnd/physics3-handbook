"""F4, Chapter 9, fig:lgd-step. The two halves at +1 and -1 as a sum of Legendre polynomials, ex:lgd-step.

The weights c_l = (2l + 1)/2 times the integral of f P_l over [-1, 1], with f = 1 for x > 0 and -1 for x < 0, by
Gauss-Legendre (40 points on each half); asserted against 3/2, -7/8, 11/16, -75/128 and 133/256 for l = 1 to 9.
(a) f (dashed) and the sums to l = 1, 3 and 9 (the last in accent) against x, on 801 points; the sum to l = 1 is
labelled below its lower end, the sum to l = 3 above its peak. Asserted: the sum to
l = 3 peaks at 1.2275 near x = 0.6547, and the sum to l = 9 reaches 1.246 at the pole x = 1 (the sum of its weights).
(b) The fraction of the mean square missed after each odd l from 1 to 19, 1 minus the sum of c_l^2/(2l + 1); it is
0.25, 0.141, 0.098 and 0.075 for l = 1 to 7 (asserted), as dots.
"""

import numpy as np
from _f4_09 import legendre

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

XG, WG = np.polynomial.legendre.leggauss(40)
XH, WH = (XG + 1) / 2, WG / 2                       # Gauss-Legendre on [0, 1]


def weight(l):
    if l % 2 == 0:
        return 0.0
    return (2 * l + 1) * float(np.sum(WH * legendre(l, XH)))


C = [weight(l) for l in range(20)]
for l, fr in ((1, 3 / 2), (3, -7 / 8), (5, 11 / 16), (7, -75 / 128), (9, 133 / 256)):
    assert abs(C[l] - fr) < 1e-12
X = np.linspace(-1, 1, 801)


def partial(n):
    return sum(C[l] * legendre(l, X) for l in range(n + 1))


S3, S9 = partial(3), partial(9)
assert round(float(S3.max()), 4) == 1.2275 and abs(X[S3.argmax()] - 0.6547) < 0.003
assert round(float(S9[-1]), 3) == 1.246 and S9.argmax() == len(X) - 1
ODD = list(range(1, 20, 2))
MISS = [1 - sum(C[k] ** 2 / (2 * k + 1) for k in range(l + 1)) for l in ODD]
assert [round(m, 3) for m in MISS[:4]] == [0.25, 0.141, 0.098, 0.075]

ALT = ("(a) The dashed pattern, -1 for negative x and 1 for positive x, and its sums up to l = 1, 3 and 9 against "
       "x = cos theta. The sum to l = 1 is a straight line 1.5 x; the sums to l = 3 and 9, the last highlighted, "
       "pass through zero at the equator, rise above 1 next to it and swing about 1 toward the pole, where the sum "
       "to 9 ends at 1.25; the negative side is the mirror image. (b) The fraction of the mean square missed, as "
       "dots against l = 1, 3, 5 up to 19: 0.25 after l = 1, then 0.14, 0.10, 0.075 and on down more and more "
       "slowly.")


@figure("f4-09-step", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def step(a, b):
    f = ph.Frame(a, (-1.15, 1), (-1.6, 1.6), box=(0, 0, 2.0, 1.6))
    f.axes("x", "", xticks=[-1, 0, 1], yticks=[-1, 0, 1], xticklabels=["-1", "", "1"], grid=False, xat=0,
           yat=-1.15)
    f.curve(([-1, 0, 0, 1], [-1, -1, 1, 1]), color="ink", width=style.VECTOR, dash="dashed")
    for n, w in ((1, style.CTRL), (3, style.VECTOR)):
        f.curve((X, partial(n)), color="ink", width=w)
    f.curve((X, S9), color="accent", width=style.CURVE)
    a.label(f(-0.9, -1.35), "\\ell \\le 1", pos="below right", size="small", gap=3)
    a.label(f(float(X[S3.argmax()]), float(S3.max())), "\\ell \\le 3", pos="above", size="small", gap=3)
    a.caption = "the sums"

    g = ph.Frame(b, (0, 20), (0, 0.3), box=(0, 0, 2.0, 1.6))
    g.axes("\\ell", "", xticks=[0, 5, 10, 15, 20], yticks=[0, 0.1, 0.2, 0.3], grid=False)
    for l, m in zip(ODD, MISS):
        g.point(l, m, r=1.6)
    b.label(g(1, MISS[0]), "0.25", pos="right", size="small", gap=4)
    b.caption = "the fraction missed"

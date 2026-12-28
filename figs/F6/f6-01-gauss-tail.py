"""F6, Chapter 1, fig:prb-gauss-tail. The Poisson distribution of mean 4.2 against the Gaussian of the same mean and
variance, on a logarithmic axis.

The bars are P(k | 4.2) for k from 0 to 15. The curve is the Gaussian density with the mean 4.2 and the variance 4.2.
Near the mean the two agree; from k = 10 on the Gaussian falls far below the bars. The tail of 12 or more is 0.00137
for the Poisson distribution and 0.00018 for the Gaussian above 11.5, a factor of 7.5 smaller (GaussApprox in
examples/F6/fourlep).
"""
import math

from _f6_01 import B, logbar, logticks, poisson, tail

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def gauss(x, mu):
    return math.exp(-(x - mu) ** 2 / (2 * mu)) / math.sqrt(2 * math.pi * mu)


def gauss_tail(z):
    return 0.5 * math.erfc(z / math.sqrt(2))


G12 = gauss_tail((11.5 - B) / math.sqrt(B))
assert round(tail(12, B), 5) == 0.00137 and round(G12, 5) == 0.00018
assert round(tail(12, B) / G12, 1) == 7.5
assert round(gauss_tail((12 - B) / math.sqrt(B)), 7) == 0.0000706
X7 = B + math.sqrt(2 * B * math.log(1e7 / math.sqrt(2 * math.pi * B)))   # where the curve meets 1e-7
assert 15.2 < X7 < 15.3 and gauss(15, B) > 1e-7 and poisson(15, B) / gauss(15, B) > 50

ALT = ("A graph on a logarithmic axis, from 0.0000001 to 1, against the count k, from 0 to 15. Bars show the Poisson "
       "probabilities of mean 4.2, and a curve shows the Gaussian of the same mean and variance. Up to k = 8 the "
       "curve passes close to the tops of the bars. Beyond k = 10 it falls ever further below them: at k = 15 the "
       "bar is near 0.00003 and the curve near 0.0000002. A short dashed line marks where 12 or more begins.")


@figure("f6-01-gauss-tail", size=(FULL, 2.4), aspect="auto", alt=ALT)
def gausstail(c):
    f = ph.Frame(c, (-0.8, 15.8), (-7, 0), box=(0, 0, 5.0, 1.9))
    f.axes("k", "\\text{probability}", "", "", xticks=[0, 3, 6, 9, 12, 15], yticks=[], grid=False, over=0.1)
    logticks(c, f, (1e-7, 1e-5, 1e-3, 1e-1), "y")
    for k in range(16):
        logbar(c, f, k - 0.36, k + 0.36, poisson(k, B), -7, color="ink", k=0.8)
    f.curve(lambda x: math.log10(gauss(x, B)), -0.8, X7, color="accent")
    c.segment(f(11.5, -7), f(11.5, -2.7), color="ink", width=style.CTRL, dash="dashed")
    c.text(f(10.0, -0.4), "Poisson", pos="center")
    c.text(f(13.8, -0.4), "Gaussian", pos="center", color="accent")

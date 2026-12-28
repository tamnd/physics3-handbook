"""F6, Chapter 2, fig:lik-poisson-12. One formula read two ways: P(k | mu) as a distribution of the count and as a
function of the mean.

(a) P(k | 12) for k from 0 to 30: bars whose heights add up to 1. (b) P(12 | mu) for mu from 0 to 30: the likelihood
of the mean when 12 counts were seen. It is largest at mu = 12, where it is 0.114, and it leans to the right.
"""
import math

from _f6_02 import hbar, logpoisson

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

assert abs(sum(math.exp(logpoisson(k, 12)) for k in range(200)) - 1) < 1e-12
assert round(math.exp(logpoisson(12, 12)), 3) == 0.114
assert math.exp(logpoisson(12, 16)) > math.exp(logpoisson(12, 8))

ALT = ("Two graphs with the same vertical scale, probability from 0 to 0.12. (a) Bars of P of k given 12 for the "
       "count k from 0 to 30; they rise to a top of 0.114 at k equal to 11 and 12 and fall away on both sides. "
       "(b) A smooth curve of P of 12 given mu for the mean mu from 0 to 30; it rises to a top of 0.114 at mu "
       "equal to 12, marked by a dot, and falls more slowly on the right than on the left.")


@figure("f6-02-poisson-12", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def two(a, b):
    f = ph.Frame(a, (-1, 31), (0, 0.13), box=(0, 0, 2.3, 1.7))
    f.axes("k", "P(k \\mid 12)", "", "", xticks=[0, 10, 20, 30], yticks=[0, 0.05, 0.1], grid=False, over=0.1)
    for k in range(31):
        hbar(a, f, k - 0.4, k + 0.4, math.exp(logpoisson(k, 12)), color="ink", k=0.7)
    a.caption = "$\\mu = 12$"
    g = ph.Frame(b, (0, 31), (0, 0.13), box=(0, 0, 2.3, 1.7))
    g.axes("\\mu", "P(12 \\mid \\mu)", "", "", xticks=[0, 10, 20, 30], yticks=[0, 0.05, 0.1], grid=False, over=0.1)
    g.curve(lambda mu: math.exp(logpoisson(12, mu)), 0.01, 31, color="accent")
    g.point(12, math.exp(logpoisson(12, 12)), r=2.1, color="accent")
    b.caption = "$k = 12$"

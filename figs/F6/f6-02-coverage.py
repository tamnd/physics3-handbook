"""F6, Chapter 2, fig:lik-coverage. How often the interval of one Poisson count holds the true mean.

The interval of a count k is the set of means where ln L has fallen by less than 1/2 from its top at k. It holds the
true mean mu when ln P(k | mu) >= ln P(k | k) - 1/2, so the coverage is the sum of P(k | mu) over those k, as Coverage
in examples/F6/likelihood. The curve jumps where an end of the interval of some count crosses mu; the dashed line
is 0.683, the coverage of the Gaussian rule. Below a mean of 5 the coverage swings between 0.31, just above
mu = 0.5 where the count 0 stops covering, and 0.98; from 10 to 20 it stays between 0.62 and 0.75.
"""
import math

from _f6_02 import logpoisson

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def coverage(mu):
    return sum(math.exp(logpoisson(k, mu)) for k in range(int(mu + 10 * math.sqrt(mu) + 20))
               if logpoisson(k, mu) >= logpoisson(k, k) - 0.5)


# TestCoverage in examples/F6/likelihood
for mu, c in ((0.5, 0.9098), (1, 0.5518), (2, 0.7218), (3, 0.6161), (10, 0.6442)):
    assert abs(coverage(mu) - c) < 5e-5, (mu, coverage(mu))
assert abs(coverage(1) - 1.5 / math.e) < 1e-12

XS = [0.02 + 19.98 * i / 2000 for i in range(2001)]
YS = [coverage(x) for x in XS]
PIECES, cur = [], [(XS[0], YS[0])]
for x, y in zip(XS[1:], YS[1:]):
    if abs(y - cur[-1][1]) > 0.02:
        PIECES.append(cur)
        cur = []
    cur.append((x, y))
PIECES.append(cur)
assert 0.30 < min(YS) < 0.31 and 0.98 < max(YS) < 0.99
assert all(0.61 < y < 0.75 for x, y in zip(XS, YS) if x >= 10)

ALT = ("A graph of the coverage, from 0.2 to 1, against the true mean mu, from 0 to 20. A saw-tooth curve made of "
       "many short pieces with jumps between them. Near mu = 0 it starts at 0.98, just above 0.5 it drops to 0.31, "
       "up to 5 it swings widely, and beyond 10 the swings shrink to between 0.62 and 0.75 around a dashed "
       "horizontal line at 0.683.")


@figure("f6-02-coverage", size=(FULL, 2.2), aspect="auto", alt=ALT)
def cover(c):
    f = ph.Frame(c, (0, 20), (0.2, 1), box=(0, 0, 5.0, 1.7))
    f.axes("\\mu", "\\text{coverage}", "", "", xticks=[0, 5, 10, 15, 20], yticks=[0.2, 0.4, 0.6, 0.8, 1],
           grid=False, over=0.1)
    c.segment(f(0, 0.683), f(20, 0.683), color="ink", width=style.CTRL, dash="dashed")
    for p in PIECES:
        if len(p) > 1:
            f.curve(([x for x, _ in p], [y for _, y in p]), color="accent")

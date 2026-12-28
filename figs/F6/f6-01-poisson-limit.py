"""F6, Chapter 1, fig:prb-poisson-limit. The binomial distribution with many trials and a small probability, against
the Poisson distribution with the same mean.

(a) 1000 trials with eps = 0.002, mean 2: the binomial bars and the Poisson points agree to 0.0003. (b) 10 trials with
eps = 0.2, the same mean: the binomial is narrower, and the two differ by up to 0.03.
"""

from _f6_01 import binomial, hbar, poisson

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

D1 = max(abs(binomial(k, 1000, 0.002) - poisson(k, 2)) for k in range(12))
D2 = max(abs(binomial(k, 10, 0.2) - poisson(k, 2)) for k in range(11))
assert D1 < 0.0003 and 0.02 < D2 < 0.035
assert round(poisson(1, 2), 3) == round(poisson(2, 2), 3) == 0.271
assert round(binomial(2, 10, 0.2), 3) == 0.302

ALT = ("Two bar charts of probability, from 0 to 0.35, against the count k, from 0 to 8. Each has bars of a binomial "
       "distribution and dots of the Poisson distribution of mean 2. (a) 1000 trials with probability 0.002: every "
       "dot sits on the top of its bar. (b) 10 trials with probability 0.2: the bars at 2 and 3 stand above "
       "their dots, and the others end below them, the farthest at 0.")


@figure("f6-01-poisson-limit", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def limit(a, b):
    for cv, (n, eps) in ((a, (1000, 0.002)), (b, (10, 0.2))):
        f = ph.Frame(cv, (-0.7, 8.7), (0, 0.35), box=(0, 0, 2.3, 1.7))
        f.axes("k", "", "", "", xticks=[0, 2, 4, 6, 8], yticks=[0, 0.1, 0.2, 0.3], grid=False, over=0.1)
        for k in range(9):
            hbar(cv, f, k - 0.36, k + 0.36, binomial(k, n, eps), color="accent", k=0.65)
            f.point(k, poisson(k, 2), r=1.9, color="ink")
        cv.caption = f"$n = {n}$, $\\varepsilon = {eps}$"

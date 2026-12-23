"""Q1, Chapter 7, fig:dcy-binom-poisson. The binomial distribution of the number of decays k for n = 10 and n = 100
nuclei with the mean np = 3.87, beside the Poisson law with mu = 3.87 (eq:dcy-binomial, eq:dcy-poisson), for k from
0 to 11. The largest difference from the Poisson law is 0.055 for n = 10 and 0.004 for n = 100."""

import sys

sys.path.insert(0, "figs/Q1")

from _q1_07 import bar, binomial, poisson  # noqa: E402

from phb.figlib import FULL, figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A bar chart of the probability, from 0 to 0.25, against the number of decays k, from 0 to 11. For each k three"
       " bars stand side by side: the binomial with n equal to 10, the binomial with n equal to 100, and the Poisson "
       "law with mean 3.87. All three peak at k equal to 3 or 4. The bars for n equal to 10 are taller near the peak "
       "and shorter in the tails than the others. The bars for n equal to 100 are close to the Poisson bars "
       "everywhere.")

MU = 3.87
KS = range(12)
B10 = [binomial(k, 10, MU / 10) for k in KS]
B100 = [binomial(k, 100, MU / 100) for k in KS]
PO = [poisson(k, MU) for k in KS]
assert f"{max(abs(binomial(k, 10, MU / 10) - poisson(k, MU)) for k in range(11)):.3f}" == "0.055"
assert f"{max(abs(binomial(k, 100, MU / 100) - poisson(k, MU)) for k in range(101)):.3f}" == "0.004"
assert max(B10) < 0.26 and max(B10) > max(PO)
SERIES = [("series1", B10, r"\mathrm{binomial},\ n = 10"), ("series2", B100, r"\mathrm{binomial},\ n = 100"),
          ("series3", PO, r"\mathrm{Poisson},\ \mu = 3.87")]


@figure("q1-07-binom-poisson", size=(FULL, 2.4), alt=ALT)
def binom_poisson(c):
    g = ph.Frame(c, (-0.6, 11.6), (0, 0.26), box=(0, 0, 7.4, 2.8))
    g.axes("k", "P", xticks=list(KS), yticks=[0, 0.05, 0.1, 0.15, 0.2, 0.25], over=(0.25, 0.1))
    for j, (col, ps, _) in enumerate(SERIES):
        for k, p in zip(KS, ps, strict=True):
            bar(c, g, k + (j - 1) * 0.27, 0.25, p, color=col)
    for j, (col, _, lab) in enumerate(SERIES):
        y = 0.23 - 0.03 * j
        bar(c, g, 8.0, 0.3, y + 0.012, color=col, base=y)
        c.label(g(8.3, y + 0.006), lab, pos="right", color="ink")

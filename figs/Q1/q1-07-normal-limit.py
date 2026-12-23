"""Q1, Chapter 7, fig:dcy-normal-limit. The Poisson law (bars) and the Gaussian with the same mean and standard
deviation (curve): (a) mu = 3.87, sigma = 1.97, k from 0 to 12; (b) mu = 100, sigma = 10, k from 65 to 135. The
numbers of the text: for mu = 3.87 the share above mu + 2 sigma is 4.4 percent against the Gaussian's 2.3 percent; for
mu = 100, P(90 <= k <= 110) = 0.7065 against 0.7063 for the Gaussian with the half-integer correction."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_07 import bar, poisson  # noqa: E402

from phb.figlib import FULL, figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("Two panels. Panel (a): bars of the Poisson probability for mean 3.87 at k from 0 to 12, with a smooth bell "
       "curve of the Gaussian with the same mean and standard deviation drawn over them. The bars lean to the left of "
       "the curve near zero and have a longer tail on the right. Panel (b): bars of the Poisson probability for mean "
       "100 at k from 65 to 135, with the Gaussian curve of mean 100 and standard deviation 10 drawn over them; the "
       "bars follow the curve closely on both sides.")


def gauss(x: float, mu: float) -> float:
    s = math.sqrt(mu)
    return math.exp(-((x - mu) / s) ** 2 / 2) / (s * math.sqrt(2 * math.pi))


def phi(z: float) -> float:
    return (1 + math.erf(z / math.sqrt(2))) / 2


M1, M2 = 3.87, 100.0
S1 = math.sqrt(M1)
assert f"{S1:.2f}" == "1.97"
assert f"{100 * sum(poisson(k, M1) for k in range(60) if k > M1 + 2 * S1):.1f}" == "4.4"
assert f"{100 * (1 - phi(2)):.1f}" == "2.3"
assert f"{sum(poisson(k, M2) for k in range(90, 111)):.4f}" == "0.7065"
assert f"{phi(1.05) - phi(-1.05):.4f}" == "0.7063"


@figure("q1-07-normal-limit", size=(FULL, 2.5), alt=ALT)
def normal_limit(c):
    g = ph.Frame(c, (-0.7, 12.7), (0, 0.22), box=(0, 0, 3.3, 2.8))
    g.axes("k", "P", xticks=[0, 2, 4, 6, 8, 10, 12], yticks=[0, 0.05, 0.1, 0.15, 0.2], over=(0.2, 0.25))
    for k in range(13):
        bar(c, g, k, 0.7, poisson(k, M1), color="series1")
    g.curve(lambda x: gauss(x, M1), -0.7, 12.7, color="series2")
    c.text(g(12.7, 0.22) + (-0.05, 0.1), "(a)", pos="below left")
    h = ph.Frame(c, (63, 137), (0, 0.045), box=(4.6, 0, 7.9, 2.8))
    h.axes("k", "P", xticks=[70, 85, 100, 115, 130], yticks=[0, 0.01, 0.02, 0.03, 0.04], over=(0.2, 0.25))
    for k in range(65, 136):
        bar(c, h, k, 0.8, poisson(k, M2), color="series1", k=0.55)
    h.curve(lambda x: gauss(x, M2), 63, 137, color="series2")
    c.text(h(137, 0.045) + (-0.05, 0.1), "(b)", pos="below left")

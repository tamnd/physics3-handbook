"""F1, Chapter 1, fig:fer-spread-vs-n. The factor of uncertainty of a product of n factors, each uncertain by a factor of
3: the worst case 3^n against the factor for independent errors, 3^sqrt(n), on a log axis.
"""

import math

from phb.figlib import WIDE, figure

from _f1_01 import Frame, log_ticks

NMAX = 8
assert round(3**5) == 243 and abs(3 ** math.sqrt(5) - 11.7) < 0.05

ALT = ("A graph with the number of factors n from 1 to 8 across and the factor of uncertainty up, on a log axis from "
       "1 to 10 000. Two lines of dots start together at 3 for n = 1. The upper one, the worst case 3 to the n, rises "
       "in a straight line to 6561 at n = 8. The lower one, 3 to the root of n, rises slowly to about 22 at n = 8. "
       "At n = 5 the dots are marked 243 and 11.7.")


@figure("f1-01-spread-vs-n", size=(WIDE, 2.5), alt=ALT)
def spread_vs_n(c):
    f = Frame(c, (0, NMAX + 0.5), (1, 1e4), (0, 0, 3.4, 2.0), logy=True)
    yt, yl = log_ticks(0, 4)
    yl[-1] = "10^{4}"
    f.axes(xlabel="number of factors $n$", ylabel="factor of uncertainty", xticks=range(1, NMAX + 1),
           yticks=yt, yticklabels=yl)
    ns = list(range(1, NMAX + 1))
    worst = [3.0**n for n in ns]
    ind = [3.0 ** math.sqrt(n) for n in ns]
    c.path(f.pts(ns, worst), color="ink", width=0.8, dash="dashed")
    c.path(f.pts(ns, ind), color="accent", width=1.2)
    for n, w, i in zip(ns, worst, ind):
        f.mark(n, w, color="ink", hollow=True)
        f.mark(n, i, color="accent")
    c.label(f(5, 243), "243", pos="left", gap=3)
    c.label(f(5, 3 ** math.sqrt(5)), "11.7", pos="below", gap=3)
    c.label(f(6.2, 3.0**6.2), "3^{n}", pos="left", gap=4)
    c.text(f(7.0, 3 ** math.sqrt(7.0) * 0.3), "independent, $3^{\\sqrt{n}}$", pos="center", color="accent")
    c.text(f(6.6, 3.0**7.6), "worst case", pos="left")

"""F6, Chapter 7, fig:hyp-toys. A million toy counts on the background only.

The counts of 10^6 toys drawn from the Poisson distribution of mean 4.2 (seed 7, as TestToys), from
sims/F6/higgs4l/out/toys.csv, on a log scale from 1 to 3 x 10^5. The bars of 12 and more (accent) hold 1341 toys.
The dots are 10^6 P(n | 4.2).
"""
import math

from _f6_07 import TOYS, B, N, hbar, poisson, table

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = table("toys.csv")
K = [int(k) for k in T["k"]]
COUNT = [int(n) for n in T["toys"]]
assert K == list(range(21)) and sum(n for k, n in zip(K, COUNT) if k >= N) == TOYS["hits"] == 1341
assert all(abs(e - 1e6 * poisson(k, B)) < 0.01 for k, e in zip(K, T["expected"]))
assert COUNT[4] == 194111 and COUNT[12] == 902 and [k for k, n in zip(K, COUNT) if k >= 17 and n > 0] == [17, 19, 20]

ALT = ("Bars of the number of toys with each count from 0 to 20, on a log scale from 1 to 300 000. The bars rise "
       "from 15 000 at zero to 194 000 at 4 and then fall, nearly in a straight line on the log scale, to single toys "
       "at 17, 19 and 20. The bars from 12 up are coloured: 902 at 12, then fewer and fewer. Dots of the Poisson "
       "prediction sit on the tops of the bars.")


@figure("f6-07-toys", size=(FULL, 2.1), aspect="auto", alt=ALT)
def toys(c):
    f = ph.Frame(c, (-0.6, 20.6), (0, 5.5), box=(0, 0, 4.4, 1.7))
    f.axes("n", "\\text{toys}", "", "", xticks=[0, 4, 8, 12, 16, 20], yticks=[0, 1, 2, 3, 4, 5],
           yticklabels=["1", "10", "10^{2}", "10^{3}", "10^{4}", "10^{5}"], grid=False, over=0.1)
    for k, n in zip(K, COUNT):
        if n > 0:
            hbar(c, f, k - 0.4, k + 0.4, math.log10(n) if n > 1 else 0.04, color="accent" if k >= N else "muted",
                 k=0.7 if k >= N else 0.6)
    for k in K:
        e = 1e6 * poisson(k, B)
        if e > 1:
            f.point(k, math.log10(e), r=1.1, color="ink")
    c.text(f(12.6, 3.6), "1341 toys reach 12", pos="right", size="footnotesize", color="accent")

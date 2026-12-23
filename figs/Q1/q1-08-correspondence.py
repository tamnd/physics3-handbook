"""Q1, Chapter 8, fig:bhr-correspondence. The frequency of the light of a jump divided by the orbit frequency f_n of
eq:bhr-orbit-frequency, f_n = 2R_inf c/n^3, both with the nucleus at rest: for n to n - 1 the ratio is
n(2n - 1)/(2(n - 1)^2), for n to n - 2 it is 2n(n - 1)/(n - 2)^2, against n on a log axis from 2 to 1000. The second
curve starts at n = 6 (3.75); at n = 3 and 4 it is 12 and 6, above the plot. The program checks these values.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A plot of a ratio from 0 to 4 against n on a logarithmic axis from 2 to 1000. A falling curve of dots labelled"
       " n to n minus 1 starts at 3 at n equals 2 and comes down towards a horizontal dashed line at 1. A second "
       "falling curve of dots labelled n to n minus 2 starts near 3.8 at n equals 6 and comes down towards a dashed "
       "line at 2. A label at the right says classical harmonics.")


def one(n: int) -> float:
    return n * (2 * n - 1) / (2 * (n - 1) ** 2)


def two(n: int) -> float:
    return 2 * n * (n - 1) / (n - 2) ** 2


NS = [2, 3, 4, 5, 6, 7, 8, 10, 12, 15, 20, 25, 30, 40, 50, 70, 100, 150, 200, 300, 500, 700, 1000]
assert one(2) == 3 and two(3) == 12 and two(4) == 6 and two(6) == 3.75 and two(5) > 4
assert all(one(a) > one(b) > 1 for a, b in zip(NS, NS[1:])) and abs(two(1000) - 2) < 0.01


@figure("q1-08-correspondence", size=(FULL, 2.4), alt=ALT)
def correspondence(c):
    lo, hi = math.log10(2), 3.0
    g = ph.Frame(c, (lo, hi), (0, 4), box=(0, 0, 9.5, 3.4))
    at = [2, 5, 10, 20, 50, 100, 200, 500, 1000]
    g.axes("n", r"\nu/f_n", xticks=[math.log10(v) for v in at], xticklabels=[str(v) for v in at],
           yticks=[0, 1, 2, 3, 4])
    for y in (1, 2):
        c.segment(g(lo, y), g(hi, y), color="muted", width=style.CTRL, dash="dashed")
    c.text(g(hi, 1.5), "classical harmonics", pos="right", size="footnotesize", gap=4)
    for n in NS:
        g.point(math.log10(n), one(n), color="series1", r=2.0)
        if n >= 6:
            g.point(math.log10(n), two(n), color="series2", r=2.0)
    c.label(g(math.log10(4), one(4)), r"n \to n-1", pos="above right", color="series1", size="footnotesize")
    c.label(g(math.log10(8), two(8)), r"n \to n-2", pos="above right", color="series2", size="footnotesize")

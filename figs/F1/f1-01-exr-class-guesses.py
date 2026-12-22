"""F1, Chapter 1, fig:fer-exr-class-guesses. A histogram of 30 simulated guesses of the number of piano tuners in the
Chicago area, on a log axis with one bin for each half of a power of ten, and the BLS count, 150.

The guesses are the list of exr:fer-class-guesses; a guess on the edge of a bin goes into the bin above it.
"""

import math

from phb.figlib import WIDE, figure, tint

from _f1_01 import Frame, big

GUESSES = [5, 10, 10, 20, 20, 30, 50, 50, 50, 80, 100, 100, 100, 100, 150, 200, 200, 200, 300, 300, 500, 500, 1000,
           1000, 1000, 2000, 5000, 10000, 20000, 50000]
assert len(GUESSES) == 30 and sum(GUESSES) == 93075
assert round(math.exp(sum(math.log(g) for g in GUESSES) / 30)) == 219
COUNT = 150
EDGES = [10 ** (k / 2) for k in range(1, 11)]       # 3.16 to 100 000
BINS = [sum(1 for g in GUESSES if a <= g * (1 + 1e-12) < b) for a, b in zip(EDGES, EDGES[1:])]
assert sum(BINS) == 30 and max(BINS) == 10

ALT = ("A histogram on a log axis from 1 to 100 000, with bins of half a power of ten and the number of students up, "
       "from 0 to 10. From left to right the bins hold " + ", ".join(str(n) for n in BINS) + " guesses. A dashed "
       "vertical line at 150 is marked BLS count 150.")


@figure("f1-01-exr-class-guesses", size=(WIDE, 2.3), alt=ALT)
def class_guesses(c):
    f = Frame(c, (1, 1e5), (0, 12), (0, 0, 3.5, 1.7), logx=True)
    xt = [10.0**k for k in range(6)]
    f.axes(xlabel="guess", ylabel="students", xticks=xt, xticklabels=[big(int(v)) for v in xt],
           yticks=[0, 2, 4, 6, 8, 10], grid=False)
    for (a, b), n in zip(zip(EDGES, EDGES[1:]), BINS):
        if n:
            c.polygon([f(a, 0), f(b, 0), f(b, n), f(a, n)], fill=tint("accent", 0.55), color="accent", width=0.5)
    f.vline(COUNT, color="ink", width=0.8, dash="dashed", y1=11.2)
    c.text(f(COUNT, 11.2), "BLS count 150", pos="above")

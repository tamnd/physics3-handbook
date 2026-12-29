"""F6, Chapter 6, fig:mce-resample. Three bootstrap samples of the 15 periods of the long pendulum.

The 15 periods (top row) and the first three bootstrap samples of the simulation bootstrap, from
sims/F6/bootstrap/out/resample.csv, which lists for each sample the drawn index (from 1) and its period. Each
reading is a dot on a scale of the period, and a reading drawn more than once is a stack of dots. The bar under
each row is its mean.
"""
from collections import Counter

import numpy as np

from _f6_06 import LONG, table

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = table("resample.csv")
ROWS = [("data", list(range(1, 16)))]
for s in (1, 2, 3):
    idx = [int(i) for i, k in zip(T["index"], T["sample"]) if k == s]
    per = [p for p, k in zip(T["period"], T["sample"]) if k == s]
    assert len(idx) == 15 and all(LONG[i - 1] == p for i, p in zip(idx, per))
    ROWS.append(("sample %d" % s, idx))
assert [len(set(r[1])) for r in ROWS[1:]] == [10, 11, 8]
MEANS = [float(np.mean([LONG[i - 1] for i in r[1]])) for r in ROWS]
assert [round(m, 3) for m in MEANS] == [2.024, 2.007, 2.028, 1.985]
assert Counter(ROWS[3][1])[3] == 6 and LONG[2] == 1.92
DY, DOT, GAP = 0.3, 1.3, 1.9

ALT = ("Four rows of dots on a scale of the period from 1.90 to 2.12 seconds. The top row holds the 15 readings "
       "of the long pendulum, with small stacks at 2.00, 2.03 and 2.06 where readings repeat. Each of the three "
       "rows below is a sample of 15 readings drawn with replacement, with taller stacks where a reading was "
       "drawn more than once. The third sample has a stack of six dots at 1.92 seconds. A short bar under each "
       "row marks its mean: 2.024 for the data and 2.007, 2.028 and 1.985 for the samples.")


@figure("f6-06-resample", size=(FULL, 2.8), aspect="auto", alt=ALT)
def resample(c):
    f = ph.Frame(c, (1.90, 2.12), (-0.6, 7.4), box=(0.6, 0, 4.4, 2.6))
    f.axes("T", "", "s", "", xticks=[1.90, 1.95, 2.00, 2.05, 2.10], xticklabels=["1.90", "1.95", "2.00", "2.05",
                                                                               "2.10"], yticks=[], grid=False,
           over=0.1, xat=-0.6)
    for row, ((name, idx), mean) in enumerate(zip(ROWS, MEANS)):
        y0 = 3 * GAP - row * GAP
        color = "ink" if row == 0 else "accent"
        c.segment(f(1.90, y0), f(2.12, y0), color="light", width=style.GRID)
        seen = Counter()
        for i in sorted(idx):
            p = LONG[i - 1]
            f.point(p, y0 + 0.15 + DY * seen[p], r=DOT, color=color)
            seen[p] += 1
        c.segment(f(mean, y0 - 0.15), f(mean, y0 - 0.55), color=color, width=1.2)
        c.text(f(1.895, y0), name, pos="left", size="footnotesize", color=color)

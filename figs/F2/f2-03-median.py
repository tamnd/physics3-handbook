"""F2, Chapter 3, fig:rep-median. The mean and the median of the first ten simulated timings of the text.

(a) The ten timings (_f2_03.ONE[:10]) as a dot plot, with the mean 1.774 s and the median 1.775 s. (b) The same with
1.59 s replaced by 2.59 s, as for a missed stop: the mean moves to 1.874 s, the median to 1.79 s (asserted).
"""

import statistics

from _f2_03 import ONE, dotplot

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A = ONE[:10]
B = [2.59 if x == 1.59 else x for x in A]
assert B.count(2.59) == 1
SETS = [(A, round(statistics.fmean(A), 3), statistics.median(A)), (B, round(statistics.fmean(B), 3),
                                                                     statistics.median(B))]
assert [(m, round(md, 3)) for _, m, md in SETS] == [(1.774, 1.775), (1.874, 1.79)]

ALT = ("Simulated data, in two panels on one horizontal scale of time from 1.5 s to 2.7 s. (a) Ten dots between "
       "1.59 s and 1.88 s. A solid vertical line marks the mean, 1.774 s, and a dashed one the median, 1.775 s; the "
       "two nearly coincide. (b) The same dots, except that the one at 1.59 s is now at 2.59 s, far to the right. "
       "The solid line of the mean has moved to 1.874 s; the dashed line of the median is at 1.79 s.")


@figure("f2-03-median", size=(FULL, 3.0), panels=2, cols=1, alt=ALT)
def median(a, b):
    for c, (xs, m, md), name in zip((a, b), SETS, ("ten timings", "one missed stop"), strict=True):
        f = ph.Frame(c, (1.5, 2.7), (0, 5), box=(0, 0, 4.4, 0.7))
        f.axes("t", "", "s", "", xticks=(1.6, 1.8, 2.0, 2.2, 2.4, 2.6), yticks=[], grid=False, over=0.1)
        dotplot(c, f, xs, 0.45, 0.8, 0.012, r=2.0)
        close = abs(m - md) < 0.05            # (a): the two lines nearly coincide, so the labels go one above the other
        ym, yd = (3.4, 4.6) if close else (3.4, 3.4)
        c.segment(f(m, 0), f(m, ym), color="accent", width=style.VECTOR)
        c.segment(f(md, 0), f(md, yd), color="ink", width=style.VECTOR, dash="dashed")
        c.label(f(m, ym), f"\\text{{mean}}\\ {m:.3f}", pos="right" if close else "above right",
                color="accent", gap=3 if close else 1.5)
        c.label(f(md, yd), f"\\text{{median}}\\ {md:.3g}" if md > 1.78 else f"\\text{{median}}\\ {md:.3f}",
                pos="right" if close else "above left", color="ink", gap=3 if close else 1.5)
        c.caption = name

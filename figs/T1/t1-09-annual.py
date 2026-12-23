"""T1, Chapter 9, fig:frg-annual. The seasonal performance factors of 356 air source heat pumps.

The extract data/T1/heatpumpmonitor/extract/annual.csv of heatpumpmonitor.org [@heatpumpmonitor2026] holds the
systems with a full year of data from 1 December 2025 to 30 November 2026. The histogram takes the air source
systems at the H4 boundary, in bins 0.25 wide. The median and the quartiles are those of statistics.quantiles with
the inclusive method. The marks show the medians 2.80 and 2.44 of the Electrification of Heat trial and of an older
British trial [@eoh2023]. Asserted: 356 systems, the median 3.94, the quartiles 3.59 and 4.28, and the lowest tenth
below 3.28.
"""

import statistics

from _t1_09 import hpm

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

ROWS = hpm("annual")
COP = sorted(float(r["cop"]) for r in ROWS if r["type"] == "Air Source" and r["boundary"] == "H4")
MED = statistics.median(COP)
Q1, _, Q3 = statistics.quantiles(COP, n=4, method="inclusive")
D1 = statistics.quantiles(COP, n=10, method="inclusive")[0]
assert len(COP) == 356 and round(MED, 2) == 3.94
assert abs(Q1 - 3.59) < 0.005 and abs(Q3 - 4.28) < 0.005 and abs(D1 - 3.28) < 0.005
EDGES = [2.0 + 0.25 * k for k in range(15)]
COUNTS = [sum(1 for x in COP if lo <= x < lo + 0.25) for lo in EDGES[:-1]]
assert sum(COUNTS) == len(COP) and max(COUNTS) == 74
TRIALS = [(2.80, "trial"), (2.44, "older trial")]

ALT = ("A histogram of the seasonal performance factor of 356 air source heat pumps, from 2 to 5.5, in bins a "
       "quarter wide. The counts rise from 1 near 2.2 to a peak of 74 between 3.75 and 4, and fall to 2 between "
       "5.25 and 5.5. A solid line marks the median at 3.94. Two dashed lines further left mark 2.80, the median of "
       "a British trial in a wider mix of homes, and 2.44, that of an older trial.")


@figure("t1-09-annual", size=(WIDE, 2.4), alt=ALT)
def annual(c):
    f = ph.Frame(c, (2, 5.5), (0, 80), box=(0, 0, 3.2, 1.8))
    f.axes(r"\mathrm{SPF}", "N", "", "", xticks=[2, 3, 4, 5], yticks=[0, 20, 40, 60, 80], grid=False, over=0.12)
    for lo, n in zip(EDGES, COUNTS):
        if n:
            c.polygon([f(lo, 0), f(lo + 0.25, 0), f(lo + 0.25, n), f(lo, n)], fill=tint("series1", 0.55),
                      color="ink", width=style.CTRL)
    c.path([f(MED, 0), f(MED, 80)], color="series5", width=style.CURVE)
    c.label(f(MED, 80), "3.94", pos="right", gap=3)
    for x, words in TRIALS:
        c.path([f(x, 0), f(x, 72)], color="ink", width=style.VECTOR, dash="dashed")
    c.text(f(2.80, 64), "trial", pos="right", gap=3)
    c.text(f(2.44, 78), "older trial", pos="right", gap=3)

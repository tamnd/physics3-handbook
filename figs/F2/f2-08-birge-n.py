"""F2, Chapter 8, fig:cmb-birge-n. The Birge ratio of simulated consistent sets against n (sec:cmb-consistency).

The simulation of _f2_08 (seed 20260802) is run again here, the same draws in the same order, so that the dots are a
sample of the very sets whose median and 95th percentile _f2_08.BN_SIM holds: for each n from 2 to 20, 2000 sets of n
results, each u drawn from 0.5 to 1.5 and each value from a normal distribution of standard deviation u. The grey
dots are 40 of the 2000 values of R_B at each n, every 50th in order of size. The solid line is the median and the
dashed line the 95th percentile of R_B from the chi-square distribution (rb_quantile). The asserts check that the
draws are those of _f2_08, the printed 1.96, 1.61 and 1.29, and that every dot lies inside the frame.
"""

import random

from _f2_08 import BN_NS, BN_SIM, RB95, rb_quantile, wmean

from phb.figlib import figure, style
from phb.figlib import physics as ph

_rng = random.Random(20260802)
SAMPLE = {}
for n in BN_NS:
    rbs = []
    for _ in range(2000):
        u = [0.5 + _rng.random() for _ in range(n)]
        x = [_rng.gauss(0, v) for v in u]
        rbs.append(wmean(x, u)[3])
    rbs.sort()
    assert (rbs[len(rbs) // 2], rbs[int(0.95 * len(rbs))]) == BN_SIM[n]
    SAMPLE[n] = rbs[25::50]
assert all(len(v) == 40 for v in SAMPLE.values())
assert [f"{RB95[n]:.2f}" for n in (2, 4, 16)] == ["1.96", "1.61", "1.29"]
YMAX = 3.0
assert max(max(v) for v in SAMPLE.values()) < YMAX
MED = [rb_quantile(0.5, n) for n in BN_NS]
P95 = [rb_quantile(0.95, n) for n in BN_NS]
assert abs(P95[0] - RB95[2]) < 1e-12 and abs(P95[-1] - rb_quantile(0.95, 20)) < 1e-12

ALT = ("A plot of the Birge ratio R_B, from 0 to 3, against the number of results n from 2 to 20. Above each n a "
       "column of 40 grey dots shows the values of R_B: at n = 2 they spread from near 0 to about 2.5, and as n grows "
       "the columns shrink toward 1. A solid curve, labelled median, rises from about 0.67 at n = 2 toward 1. A "
       "dashed curve, labelled 95th percentile, falls from 1.96 at n = 2 through 1.61 at n = 4 to 1.29 at n = 16, "
       "each of these three points marked and labelled with its value.")


@figure("f2-08-birge-n", size=(4.7, 2.4), alt=ALT)
def birge_n(c):
    f = ph.Frame(c, (0, 21), (0, YMAX), box=(0, 0, 3.6, 1.9))
    f.axes("n", r"R_\mathrm{B}", "", "", xticks=(2, 5, 10, 15, 20), yticks=(0, 1, 2, 3), grid=False, over=0.12)
    for n in BN_NS:
        for k, v in enumerate(SAMPLE[n]):
            f.point(n + 0.18 * ((k % 3) - 1), v, color="muted", r=0.7)
    f.curve((BN_NS, MED), color="ink", width=style.VECTOR)
    f.curve((BN_NS, P95), color="accent", dash="dashed")
    for n in (2, 4, 16):
        f.point(n, RB95[n], color="accent", r=1.8)
        c.label(f(n, RB95[n]), f"{RB95[n]:.2f}", pos="above right", gap=3, color="accent", halo=True)
    c.label(f(20, MED[-1]), r"\text{median}", pos="below left", gap=6, halo=True)
    c.label(f(9, P95[7]), r"\text{95th percentile}", pos="above", gap=8, color="accent", halo=True)

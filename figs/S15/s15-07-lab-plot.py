"""S15, Chapter 7, fig:mom-cars-plot (sec:mom-cars-lab, tbl:mom-cars-results). The simulated readings of _s15_07e.py:
the two cars before and after the bouncy and the sticky collision. (a) The total momentum with its uncertainty: the
error bars before and after overlap in each run. (b) The kinetic energy with its uncertainty: in each run the bar
after lies below the bar before. Before: ink dots; after: accent dots.
"""

from _s15_07e import B, S

from phb.figlib import figure
from phb.figlib import physics as ph

XS = (1.0, 2.2, 3.8, 5.0)                   # bouncy before, after; sticky before, after
P = [B["p"][0], B["p"][2], S["p"][0], S["p"][2]]
DP = [B["p"][1], B["p"][3], S["p"][1], S["p"][3]]
K = [B["k"][0], B["k"][2], S["k"][0], S["k"][2]]
DK = [B["k"][1], B["k"][3], S["k"][1], S["k"][3]]
assert [f"{x:.3f}" for x in P] == ["0.175", "0.172", "0.135", "0.137"]
assert [f"{x:.0f}" for x in K] == ["84", "64", "50", "33"]
assert all(abs(P[i] - P[i + 1]) < DP[i] + DP[i + 1] for i in (0, 2))
assert all(K[i] - DK[i] > K[i + 1] + DK[i + 1] for i in (0, 2))

ALT = ("Two graphs, each with four dots with error bars: before and after for the bouncy run, then before and after "
       "for the sticky run. (a) The total momentum p in kilogram metres per second, from 0.12 to 0.19: about 0.175 "
       "and 0.172 for the bouncy run, and 0.135 and 0.137 for the sticky run. In each run the error bars before and "
       "after overlap. (b) The kinetic energy K in millijoules, from 20 to 100: about 84 and 64 for the bouncy run, "
       "and 50 and 33 for the sticky run. In each run the error bar after lies below the error bar before.")

TL = [r"\text{before}", r"\text{after}"] * 2


def panel(c, yr, ys, dys, ticks, name, unit):
    f = ph.Frame(c, (0.3, 5.7), yr, box=(0, 0, 2.2, 1.8))
    f.axes("", name, "", unit, xticks=list(XS), yticks=ticks, xticklabels=TL, over=(0.15, 0.15))
    for i, (x, y, d) in enumerate(zip(XS, ys, dys)):
        f.errorbars([x], [y], yerr=[d], color="ink" if i % 2 == 0 else "accent")
    for xm, w in ((1.6, "bouncy"), (4.4, "sticky")):
        c.text(f(xm, yr[0]) + (0, -0.24), w, pos="below")


@figure("s15-07-lab-plot", size=(5.0, 2.4), panels=2, ratios=(1, 1), alt=ALT)
def lab_plot(a, b):
    a.caption = "the total momentum"
    panel(a, (0.12, 0.19), P, DP, [0.12, 0.14, 0.16, 0.18], "p", r"kg\,m/s")
    b.caption = "the kinetic energy"
    panel(b, (20, 100), K, DK, [20, 40, 60, 80, 100], "K", "mJ")

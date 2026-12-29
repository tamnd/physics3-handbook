"""F6, Chapter 6, fig:mce-boot-median. The bootstrap distribution of the median of the 15 periods.

The medians of 10 000 bootstrap samples of the long pendulum, counted in bins of 0.005 s, from
sims/F6/bootstrap/out/boot-median.csv. A median of 15 readings is one of the readings, so the counts sit on the
values of the data: 2.00, 2.03 and 2.06 s take 95 percent. The dashed line is the median of the data, 2.03 s, and
the grey band is the 95 percent percentile interval from 1.99 to 2.07 s.
"""
from _f6_06 import BOOT, hbar, table

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = table("boot-median.csv")
COUNT = {round(m, 3): int(n) for m, n in zip(T["median"], T["count"]) if n > 0}
assert sum(COUNT.values()) == 10000
assert COUNT == {1.98: 44, 1.99: 215, 2.00: 3769, 2.03: 3836, 2.06: 1876, 2.07: 219, 2.08: 38, 2.09: 3}
assert round((COUNT[2.00] + COUNT[2.03] + COUNT[2.06]) / 10000, 2) == 0.95
LO, HI = BOOT["median_q025"], BOOT["median_q975"]

ALT = ("A histogram of bootstrap medians against the period from 1.96 to 2.11 seconds, with counts up to 4000. "
       "Three tall bars stand at 2.00, 2.03 and 2.06 seconds, with about 3800, 3800 and 1900 samples. Small bars "
       "sit at 1.98, 1.99, 2.07, 2.08 and 2.09. A grey band covers 1.99 to 2.07 and a dashed line marks 2.03.")


@figure("f6-06-boot-median", size=(FULL, 2.2), aspect="auto", alt=ALT)
def boot_median(c):
    f = ph.Frame(c, (1.96, 2.11), (0, 4300), box=(0, 0, 4.4, 1.8))
    f.axes("\\tilde T", "\\text{samples}", "s", "", xticks=[1.97, 2.00, 2.03, 2.06, 2.09],
           xticklabels=["1.97", "2.00", "2.03", "2.06", "2.09"], yticks=[0, 1000, 2000, 3000, 4000],
           grid=False, over=0.1)
    c.region([f(LO - 0.0025, 0), f(HI + 0.0025, 0), f(HI + 0.0025, 4300), f(LO - 0.0025, 4300)], color="muted",
             k=0.88)
    for m, n in COUNT.items():
        hbar(c, f, m - 0.0025, m + 0.0025, n, color="accent")
    c.segment(f(BOOT["median"], 0), f(BOOT["median"], 4300), color="ink", width=style.CTRL, dash="dashed")

"""F6, Chapter 6, fig:mce-boot-ratio. The bootstrap distribution of the ratio of the two mean periods.

The ratio of the mean periods of the long and the short pendulum for 10 000 bootstrap samples, each drawing the 15
pairs of readings with replacement, counted in bins of 0.004, from sims/F6/bootstrap/out/boot-hist.csv. The curve
is the normal density with the mean 2.0308 and the propagated error 0.0253, scaled to 10 000 samples in bins of
0.004. The grey band is the percentile interval from 1.984 to 2.080, and the dashed line is the ratio 2.
"""
import math

from _f6_06 import BOOT, hbar, table

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = table("boot-hist.csv")
W = 0.004
BINS = [(round(lo, 3), int(n)) for lo, n in zip(T["lo"], T["ratio"]) if n > 0]
assert sum(n for _, n in BINS) == 10000 and all(abs((lo - 1.930) / W - round((lo - 1.930) / W)) < 1e-6
                                                 for lo, _ in BINS)
MU, SD = BOOT["ratio"], BOOT["ratio_prop"]
LO, HI = BOOT["ratio_q025"], BOOT["ratio_q975"]
assert (MU, SD, round(LO, 3), round(HI, 3)) == (2.0308, 0.0253, 1.984, 2.080)
assert round((MU - 2) / BOOT["ratio_boot"], 1) == 1.2


def normal(x):
    """The normal density of the propagated error, scaled to the counts of 10 000 samples in bins of W."""
    return 10000 * W * math.exp(-0.5 * ((x - MU) / SD) ** 2) / (SD * math.sqrt(2 * math.pi))


ALT = ("A histogram of 10000 bootstrap ratios against the ratio from 1.93 to 2.14, with counts up to 700. The "
       "bars form a hump that peaks near 2.03 at about 650 samples and spreads from 1.94 to 2.13. A smooth "
       "normal curve lies over the bars and follows them closely. A grey band covers 1.984 "
       "to 2.080, and a dashed line at 2 lies inside the band, left of the peak.")


@figure("f6-06-boot-ratio", size=(FULL, 2.2), aspect="auto", alt=ALT)
def boot_ratio(c):
    f = ph.Frame(c, (1.93, 2.14), (0, 720), box=(0, 0, 4.4, 1.8))
    f.axes("\\bar T_\\mathrm{long}/\\bar T_\\mathrm{short}", "\\text{samples}", "", "", xticks=[1.95, 2.00, 2.05, 2.10],
           xticklabels=["1.95", "2.00", "2.05", "2.10"], yticks=[0, 200, 400, 600], grid=False, over=0.1)
    c.region([f(LO, 0), f(HI, 0), f(HI, 720), f(LO, 720)], color="muted", k=0.88)
    for lo, n in BINS:
        hbar(c, f, lo, lo + W, n, color="accent")
    f.curve(normal, 1.93, 2.14, color="ink", width=style.VECTOR)
    c.segment(f(2, 0), f(2, 720), color="ink", width=style.CTRL, dash="dashed")

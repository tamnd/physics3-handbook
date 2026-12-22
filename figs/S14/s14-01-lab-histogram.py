"""S14, Chapter 1, fig:msr-lab-histogram. Histograms of 20 hand times and 20 acoustic times of one fall (simulated).

The readings are HAND and ACOUSTIC in _s14_01.py, simulated for a fall from a table 0.76 m high. (a) The hand times in
bins of 0.02 s: mean 0.398 s, range 0.17 s. (b) The acoustic times in bins of 0.002 s on the same time axis: mean
0.393 s, range 0.014 s. The vertical line in each panel is the mean.
"""

from _s14_01 import ACOUSTIC, HAND, counts

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LO, HI, YMAX = 0.28, 0.52, 10
SETS = [("hand", HAND, 0.02), ("acoustic", ACOUSTIC, 0.002)]

ALT = ("Two histograms of time, one above the other, on the same axis from 0.28 to 0.52 seconds, with the number of "
       "times up to 10. (a) The hand times spread in wide bars from 0.30 to 0.50 seconds, highest near 0.40. (b) The "
       "acoustic times make a narrow spike of thin bars between 0.386 and 0.400 seconds. A vertical line in each "
       "panel marks the mean, near 0.40 seconds.")


@figure("s14-01-lab-histogram", size=(FULL, 3.4), panels=2, cols=1, aspect="auto", alt=ALT)
def histograms(a, b):
    for c, (name, data, w) in zip((a, b), SETS):
        f = ph.Frame(c, (LO, HI), (0, YMAX))
        f.axes("t", "", "s", "", xticks=[0.30, 0.35, 0.40, 0.45, 0.50], yticks=[0, 5, 10],
               xticklabels=["0.30", "0.35", "0.40", "0.45", "0.50"], over=(0.012, 0.8))
        n = round((HI - LO) / w)
        for k, m in enumerate(counts(data, LO, w, n)):
            if m:
                x0 = LO + k * w
                c.path([f(x0, 0), f(x0 + w, 0), f(x0 + w, m), f(x0, m)], color="ink", width=style.CTRL, closed=True,
                       fill="accent!35")
        mean = sum(data) / len(data)
        c.path([f(mean, 0), f(mean, YMAX * 0.95)], color="accent", width=style.VECTOR, dash="dashed")
        c.text(f(LO, YMAX), "number", pos="above right")
        c.text(f(HI - 0.005, YMAX * 0.8), name, pos="left")

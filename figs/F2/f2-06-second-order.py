"""F2, Chapter 6, fig:prp-second-order. The heights H = d tan(theta) of the tower of ex:prp-tower (d = 5.00 m) from the
100 000 simulated angles of _f2_06.SIM_TOW, normal about 85 degrees with the standard deviation 0.5 degree
(random.Random(20261305)); nothing here was measured.

(a) The histogram of the heights from 40 to 80 m in bins 1 m wide; it has a longer tail to the right. The normal curve
with the mean H = 57.15 m and the standard deviation 5.74 m of the law, scaled to the 100 000 heights and the bin
width, is drawn over it. Two vertical lines mark the median, 57.11 m, and the mean, 57.71 m, of the heights.
(b) The standard deviation of the heights by three methods as horizontal bars: the law, 5.74 m; the second-order rule
of eq:prp-second-order, 5.97 m; the simulation, 6.01 m. The asserts check the numbers of the caption.
"""

import math

from _f2_06 import D_TOW, DEG, H_TOW, SIM_MEAN, SIM_MED, SIM_SD, SIM_TOW, TH_TOW, U_TH, U_TOW_2, U_TOW_LIN

from _f2_03 import hbar

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

H0, H1, BIN = 40, 80, 1
COUNT = [0] * ((H1 - H0) // BIN)
for h in SIM_TOW:
    if H0 <= h < H1:
        COUNT[int((h - H0) // BIN)] += 1
TOP = max(COUNT)
N = len(SIM_TOW)


def normal(h):
    return N * BIN * math.exp(-0.5 * ((h - H_TOW) / U_TOW_LIN) ** 2) / (U_TOW_LIN * math.sqrt(2 * math.pi))


ABOVE = sum(1 for h in SIM_TOW if h > H_TOW + 2 * U_TOW_LIN)
BELOW = sum(1 for h in SIM_TOW if h < H_TOW - 2 * U_TOW_LIN)
assert N == 100000 and (D_TOW, round(TH_TOW / DEG, 6), round(U_TH / DEG, 6)) == (5.0, 85, 0.5)
assert (round(H_TOW, 2), round(U_TOW_LIN, 2), round(SIM_MED, 2), round(SIM_MEAN, 2)) == (57.15, 5.74, 57.11, 57.71)
assert (round(U_TOW_2, 2), round(SIM_SD, 2)) == (5.97, 6.01)
assert ABOVE > 1.5 * BELOW and sum(COUNT) > 0.99 * N
YMAX = 1.15 * max(TOP, normal(H_TOW))
METHODS = ((r"\text{law}", U_TOW_LIN), (r"\text{second order}", U_TOW_2), (r"\text{simulation}", SIM_SD))

ALT = ("Simulated data, in two panels. (a) A histogram of heights H in m from 40 to 80, a hump that peaks near 56 m and "
       "falls more slowly to the right than to the left. A smooth bell curve labelled law is drawn over it, centred "
       "at 57.15 m. Two close vertical lines are labelled median, 57.11, and mean, 57.71. (b) Three horizontal bars "
       "of the standard deviation in m: law, 5.74; second order, 5.97; simulation, 6.01.")


def hist(c):
    f = ph.Frame(c, (H0, H1), (0, YMAX), box=(0, 0, 3.0, 2.2))
    f.axes("H", "", "m", "", xticks=(40, 50, 60, 70, 80), yticks=[], grid=False, over=0.12)
    for k, m in enumerate(COUNT):
        hbar(c, f, H0 + k * BIN, H0 + (k + 1) * BIN, m, color="accent")
    pts = f.curve(normal, H0, H1, color="ink", width=style.VECTOR)
    c.label(f(46, normal(46)), r"\text{law}", pos="above left", gap=3)
    top = YMAX * 0.97
    c.segment(f(SIM_MED, 0), f(SIM_MED, top), color="ink", width=style.CTRL, dash="dashed")
    c.segment(f(SIM_MEAN, 0), f(SIM_MEAN, top), color="ink", width=style.CTRL)
    c.label(f(SIM_MED, top), f"\\text{{median}}\\ {SIM_MED:.2f}", pos="left", gap=3, size="footnotesize")
    c.label(f(SIM_MEAN, top), f"\\text{{mean}}\\ {SIM_MEAN:.2f}", pos="right", gap=3, size="footnotesize")
    c.label(f(H1, YMAX * 0.6), r"\text{simulated}", pos="left", gap=0, size="footnotesize")
    assert len(pts) > 0


def bars(c):
    xmax = 7.0
    f = ph.Frame(c, (0, xmax), (0, 3.4), box=(0, 0, 1.6, 2.2))
    f.axes(r"\sigma(H)", "", "m", "", xticks=(0, 2, 4, 6), yticks=[], grid=False, over=(0.1, 0.0))
    for i, (lab, v) in enumerate(METHODS):
        y = 2.8 - 1.05 * i
        c.polygon([f(0, y - 0.25), f(v, y - 0.25), f(v, y + 0.25), f(0, y + 0.25)], color="accent",
                  width=style.CTRL, fill="accent")
        c.label(f(0, y + 0.25), lab, pos="above right", gap=2)
        c.label(f(v, y), f"{v:.2f}", pos="right", gap=3, size="footnotesize")


@figure("f2-06-second-order", size=(FULL, 2.7), panels=2, ratios=(1.75, 1), alt=ALT)
def second_order(a, b):
    hist(a)
    bars(b)

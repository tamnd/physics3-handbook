"""F2, Chapter 7, fig:cov-histograms. The errors of the sum and of the difference for 10 000 tapes (_f2_07).

(a) A histogram of the errors of L_1 + L_2 and (b) of L_1 - L_2, in mm, from _f2_07.SUMS and DIFS (seed 20261402), on
one axis from -6 to 6 mm in bins of 0.25 mm and one scale of density (per mm). The dashed curve in each panel is the
normal density with the standard deviation of eq:cov-sum-difference, U_SUM = 2.348 mm and U_DIF = 0.627 mm. The
asserts check the printed sample standard deviations 2.353 and 0.628 mm and that no simulated error falls outside the
axis.
"""

import math

import numpy as np

from _f2_07 import DIFS, SD_DIFS, SD_SUMS, SUMS, U_DIF, U_SUM

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

LIM, W, YMAX = 6.0, 0.25, 0.75
SUM_MM, DIF_MM = 1000 * np.array(SUMS), 1000 * np.array(DIFS)
assert len(SUMS) == len(DIFS) == 10000
assert (f"{1000 * SD_SUMS:.3f}", f"{1000 * SD_DIFS:.3f}") == ("2.353", "0.628")
assert (f"{1000 * U_SUM:.3f}", f"{1000 * U_DIF:.3f}") == ("2.348", "0.627")
assert np.abs(SUM_MM).max() < LIM and np.abs(DIF_MM).max() < LIM
EDGES = np.arange(-LIM, LIM + W / 2, W)
DENS = [np.histogram(v, EDGES)[0] / (len(v) * W) for v in (SUM_MM, DIF_MM)]
assert max(DENS[1]) < YMAX - 0.05 and 1 / (math.sqrt(2 * math.pi) * 1000 * U_DIF) < YMAX - 0.05

ALT = ("Two histograms on the same axis of error in mm, from -6 to 6, with one scale of density per mm from 0 to "
       "0.75. (a) The sum: a wide, low histogram from about -4.5 to 4.5 mm, labelled s = 2.353 mm, with a dashed "
       "normal curve labelled u = 2.348 mm. (b) The difference: a narrow, tall peak within about 2 mm of zero, "
       "labelled s = 0.628 mm, with a dashed normal curve labelled u = 0.627 mm.")


def panel(c, dens, sd_s, u, name, caption):
    f = ph.Frame(c, (-LIM, LIM), (0, YMAX), box=(0, 0, 2.2, 1.6))
    f.axes(name, "", "mm", "", xticks=(-6, -3, 0, 3, 6), yticks=(0, 0.25, 0.5, 0.75), grid=False, over=0.1)
    c.label(f(-LIM, YMAX) + (0, 0.1), r"\text{density}\;(\mathrm{mm^{-1}})", pos="right", gap=4)
    pts = [f(EDGES[0], 0)]
    for k, h in enumerate(dens):
        pts += [f(EDGES[k], h), f(EDGES[k + 1], h)]
    pts.append(f(EDGES[-1], 0))
    c.polygon(pts, color="muted", width=style.CTRL, fill=tint("muted", 0.45))
    f.curve(lambda x: math.exp(-x * x / (2 * u * u)) / (math.sqrt(2 * math.pi) * u), -LIM, LIM, color="ink",
            width=style.VECTOR, dash="dashed")
    c.label(f(1.6, 0.66), rf"s = {sd_s:.3f}\ \mathrm{{mm}}", pos="right", gap=0)
    c.label(f(1.6, 0.54), rf"u = {u:.3f}\ \mathrm{{mm}}", pos="right", gap=0)
    c.caption = caption


@figure("f2-07-histograms", size=(FULL, 2.3), panels=2, share=True, alt=ALT)
def histograms(a, b):
    panel(a, DENS[0], 1000 * SD_SUMS, 1000 * U_SUM, r"\delta(L_1 + L_2)", "the sum")
    panel(b, DENS[1], 1000 * SD_DIFS, 1000 * U_DIF, r"\delta(L_1 - L_2)", "the difference")

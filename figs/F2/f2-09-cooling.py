"""F2, Chapter 9, fig:lsq-cooling. A cup of water cooling, on a linear and on a log scale (sec:lsq-linear-laws).

(a) The simulated excess temperatures CO_THETA against the times CO_T, with bars of CO_U (smaller than the dots): a
curve that flattens. (b) ln(theta/K) = CO_LN against CO_T with the line of the weighted fit CO_FIT. The bars CO_ULN,
from 0.004 to 0.015, would hide behind the dots at the scale of the plot, so they are drawn ten times longer, and a
note says so. The asserts check the numbers of the caption and of the alt text.
"""

import math

from _f2_09 import CO_FIT, CO_LN, CO_T, CO_THETA, CO_U, CO_ULN

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

BOX = (0, 0, 2.2, 2.0)
K = 10                                              # the bars of panel (b) are drawn K times longer
assert (CO_T[0], CO_T[-1], CO_T[1] - CO_T[0]) == (0.0, 20.0, 2.0)
assert (f"{min(CO_ULN):.3f}", f"{max(CO_ULN):.3f}") == ("0.004", "0.015") and CO_ULN == sorted(CO_ULN)
assert max(CO_ULN) / 1.7 * BOX[3] * 72 < 1.8 < K * min(CO_ULN) / 1.7 * BOX[3] * 72
assert CO_U / 55 * BOX[3] * 72 < 1.8
assert (f"{CO_THETA[0]:.1f}", f"{CO_THETA[-1]:.1f}", f"{CO_LN[0]:.2f}", f"{CO_LN[-1]:.2f}") == ("49.6", "13.0",
                                                                                              "3.90", "2.56")
assert (f"{CO_FIT.at(0):.2f}", f"{CO_FIT.at(20):.2f}") == ("3.91", "2.58")
assert all(2.3 < v - K * u and v + K * u < 4.0 for v, u in zip(CO_LN, CO_ULN)) and math.log(55) > CO_LN[0]

ALT = ("Two panels against the time t in min, from 0 to 20, each with eleven dots, one every 2 min. (a) The excess "
       "temperature theta in K, from 0 to 55: the dots fall from 49.6 K at t = 0 to 13.0 K at t = 20 min, steeply at "
       "first and then less steeply, on a curve that flattens. Their error bars are smaller than the dots. The word "
       "simulated stands in the lower left corner. (b) ln(theta/K), from 2.3 to 4.0: the dots fall from 3.90 to 2.56 "
       "along a straight line from 3.91 at t = 0 to 2.58 at t = 20 min. Their error bars, drawn ten times longer as a "
       "note in the lower left corner says, grow from left to right.")


def linear(c):
    f = ph.Frame(c, (-1, 21), (0, 55), box=BOX)
    f.axes("t", r"\theta", "min", "K", xticks=(0, 5, 10, 15, 20), yticks=(0, 10, 20, 30, 40, 50), grid=False,
           over=0.12)
    f.errorbars(CO_T, CO_THETA, yerr=CO_U, color="ink", r=1.8, cap=3.0)
    c.label(f(0.0, 3), r"\text{simulated}", pos="above right", gap=0, color="muted")


def logarithm(c):
    f = ph.Frame(c, (-1, 21), (2.3, 4.0), box=BOX)
    f.axes("t", r"\ln(\theta/\mathrm{K})", "min", "", xticks=(0, 5, 10, 15, 20), yticks=(2.5, 3.0, 3.5, 4.0),
           grid=False, over=0.12)
    f.curve(CO_FIT.at, 0, 20, color="accent")
    f.errorbars(CO_T, CO_LN, yerr=[K * u for u in CO_ULN], color="ink", r=1.6, cap=3.0)
    c.label(f(0.0, 2.35), rf"\text{{bars}} \times {K}", pos="above right", gap=0, color="muted")


@figure("f2-09-cooling", size=(FULL, 2.5), panels=2, share=False, ratios=(1, 1), alt=ALT)
def cooling(a, b):
    linear(a)
    logarithm(b)

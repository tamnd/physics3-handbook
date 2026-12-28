"""E3, Chapter 9, fig:fpi-airy. The Airy transmission of two lossless mirrors (eq:fpi-airy-lossless),
I_t / I_0 = 1 / (1 + F sin^2(delta/2)) with F = 4 R / (1 - R)^2, against the phase delta of one round trip from -pi
to 5 pi (three orders, the peaks at 0, 2 pi and 4 pi), for R = 0.04 (bare glass, F = 0.17), R = 0.50 (F = 8.0) and
R = 0.90 (F = 360), asserted with airy and coef_F of _e3_09. The least values, at delta = pi, are 1/(1 + F) = 0.852,
0.111 and 0.00277 (asserted). The peaks of R = 0.90 are 4/sqrt(F) = 0.21 rad wide at half height (eq:fpi-width), so
the curves are drawn on a grid of 6001 points (0.003 rad).

One style for each R: 0.04 in series1, dotted; 0.50 in series2, dashed; 0.90 in series3, solid; with a legend to
the right of the plot. The moving twin is the interactive fpi-airy.
"""

import math

import numpy as np

from _e3_07 import W
from _e3_09 import airy, coef_F
from phb.figlib import figure, style
from phb.figlib import physics as ph

CASES = [(0.04, "0.17", "series1", "dotted"), (0.50, "8.0", "series2", "dashed"), (0.90, "360", "series3", "solid")]
for _r, _f, _, _ in CASES:
    assert f"{coef_F(_r):.{len(_f.split('.')[1]) if '.' in _f else 0}f}" == _f
assert [round(float(airy(math.pi, r)), 5 if r > 0.8 else 3) for r, *_ in CASES] == [0.852, 0.111, 0.00277]
assert abs(4 / math.sqrt(coef_F(0.90)) - 0.21) < 0.005

DS = np.linspace(-math.pi, 5 * math.pi, 6001)
TICKS = [k * math.pi for k in range(6)]
TLAB = ["0", r"\pi", r"2\pi", r"3\pi", r"4\pi", r"5\pi"]

ALT = ("A graph of the transmission I t over I 0, from 0 to 1, against the phase delta of one round trip, from "
       "minus pi to 5 pi, for three pairs of mirrors that absorb nothing. With R = 0.04, F = 0.17, the curve is a "
       "gentle ripple between 1 and 0.85. With R = 0.50, F = 8.0, it has rounded peaks of 1 at 0, 2 pi and 4 pi and "
       "falls to 0.11 halfway between. With R = 0.90, F = 360, it has narrow peaks of 1 at the same places and lies "
       "almost at 0 between them. A legend at the right names the three curves.")


@figure("e3-09-airy", size=(W(1.0), 2.0), alt=ALT)
def airy_fig(c):
    f = ph.Frame(c, (-math.pi, 5 * math.pi), (0, 1), box=(0, 0, 4.2, 1.7))
    f.axes("", r"I_\mathrm{t}/I_0", xticks=TICKS, xticklabels=TLAB, yticks=[0, 0.5, 1], grid=False)
    c.label(f(5 * math.pi, 0) + (0.25, 0), r"\delta", pos="below", gap=3)
    for r, fs, col, dash in CASES:
        f.curve((DS, airy(DS, r)), color=col, width=style.CURVE, dash=dash)
    x0 = 4.75
    for i, (r, fs, col, dash) in enumerate(reversed(CASES)):
        y = 1.45 - 0.32 * i
        c.segment((x0, y), (x0 + 0.4, y), color=col, width=style.CURVE, dash=dash)
        c.label((x0 + 0.4, y), rf"R = {r:.2f},\ F = {fs}", pos="right", gap=3)

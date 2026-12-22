"""E1, Chapter 6, fig:cur-rc-lab-fit. The sample record of Lab lab:cur-rc-discharge, and the fit of a line.

The record is computed: N = round(1023 exp(-t/1.07 s) + a normal error of 0.7), with random.seed(6), every 0.05 s from
0 to 5 s, and V = N x 5.00 V/1023. (a) V against t. (b) ln(V/1 V) against t; the 66 readings with N >= 50 (filled
dots, t <= 3.25 s) give a line of slope -0.934 1/s, so RC = 1.071 s. The open dots, N < 50, are not in the fit.
"""

import math
import random

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

random.seed(6)
T = [k * 0.05 for k in range(101)]
N = [round(1023 * math.exp(-t / 1.07) + random.gauss(0, 0.7)) for t in T]
V = [n * 5.00 / 1023 for n in N]
assert N[::10][:9] == [1023, 641, 402, 251, 157, 100, 62, 41, 24]
USE = [k for k in range(101) if N[k] >= 50]
assert len(USE) == 66 and abs(T[USE[-1]] - 3.25) < 1e-9 and USE == list(range(66))
FIT = ph.linear_fit([T[k] for k in USE], [math.log(V[k]) for k in USE])
assert abs(FIT.slope + 0.934) < 0.0005 and abs(-1 / FIT.slope - 1.071) < 0.0005
assert abs(FIT.slope_err / FIT.slope ** 2 - 0.001) < 0.0005

ALT = ("Two graphs of the sample record against the time from 0 to 5 seconds. The first shows the voltage, a dot "
       "every 50 milliseconds: it falls from 5 volts along a curve that comes near zero after about 4 seconds. "
       "The second shows the natural logarithm of the voltage, a dot every 100 milliseconds. The filled dots, "
       "from 0 to 3.25 seconds, lie on a straight line that falls from 1.61 with the slope minus 0.934 per second. "
       "The open dots after 3.25 seconds, where the reading is below 50 steps, scatter more and fall "
       "below the line at the end.")


@figure("e1-06-rc-lab-fit", size=(FULL, 2.1), panels=2, alt=ALT)
def rc_lab_fit(a, b):
    f = ph.Frame(a, (0, 5), (0, 5.5), box=(0, 0, 2.4, 1.9))
    f.axes("t", "V", "s", "V", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 1, 2, 3, 4, 5])
    for t, v in zip(T, V, strict=True):
        f.point(t, v, r=1.1)
    a.caption = "voltage"
    lv = [math.log(v) if v > 0 else None for v in V]
    g = ph.Frame(b, (0, 5), (-3.5, 2), box=(0, 0, 2.4, 1.9))
    g.axes("t", r"\ln(V/1\ \mathrm{V})", "s", "", xticks=[0, 1, 2, 3, 4, 5], yticks=[-3, -2, -1, 0, 1, 2],
           xat=-3.5)
    b.path([g(0, 0), g(5, 0)], color="light", width=style.CONSTR)
    g.fit_line(FIT, 0, 5, color="accent")
    for k, (t, y) in enumerate(zip(T, lv, strict=True)):
        if y is not None and y >= -3.5 and k % 2 == 0:
            g.point(t, y, r=0.8, hollow=k not in USE)
    b.label(g(2.2, FIT(2.2)), r"\text{slope}\ {-0.934}\ \mathrm{1/s}", pos="above right", size="footnotesize",
            color="accent")
    b.caption = "logarithm and fit"

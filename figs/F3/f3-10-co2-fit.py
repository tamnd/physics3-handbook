"""F3, Chapter 10, fig:mtx-co2-fit. The straight line of least squares through the CO2 means of Mauna Loa.

The yearly means of data/F3/mauna-loa-co2 from 1990 to 2020 (31 years). The normal equations of eq:mtx-normal give
a = 350.81 umol/mol at 1990 and the slope b = 2.0144 umol/mol per year (asserted). (b) The residuals fall and then
rise: the trend curves upward, and a straight line misses it.
"""

import numpy as np
from _f3_10_co2 import co2, line_fit

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

YEAR, C, U = co2(1990, 2020)
X = YEAR - 1990
A0, B0 = line_fit(X, C)
RES = C - (A0 + B0 * X)
assert len(YEAR) == 31 and abs(A0 - 350.81) < 0.01 and abs(B0 - 2.0144) < 1e-4
assert abs(np.sqrt(np.mean(RES ** 2)) - 1.47) < 0.01 and RES[0] > 0 and RES[15] < 0 and RES[-1] > 0
assert round(C[0]) == 354 and round(C[-1]) == 414
assert -2 < RES.min() and RES.max() < 4

ALT = ("Two graphs against the year, from 1990 to 2020. (a) Dots for the yearly mean of carbon dioxide at Mauna "
       "Loa, in micromoles per mole, rising from 354 in 1990 to 414 in 2020, and the straight line of least "
       "squares through them in the accent colour, with a slope of 2.01 per year. (b) The residuals, the dots "
       "minus the line, between minus 2 and 4: they start above zero, fall below it in the middle years, and rise "
       "above it again at the end, in the shape of a bowl.")

YLAB = r"\mathrm{CO_2}\;(\mu\mathrm{mol/mol})"


@figure("f3-10-co2-fit", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def co2_fit(a, b):
    f = ph.Frame(a, (1988, 2022), (350, 420), box=(0, 0, 3.0, 2.2))
    f.axes("", "", xticks=(1990, 2000, 2010, 2020), yticks=(350, 370, 390, 410))
    a.label(f(1988, 420) + (0, 0.25), YLAB, pos="right", gap=0)
    a.label(f(2022, 350) + (0.25, 0), r"\text{year}", pos="right", gap=2)
    f.curve(lambda t: A0 + B0 * (t - 1990), 1989, 2021, color="accent", width=style.CURVE)
    for t, y in zip(YEAR, C):
        a.point(f(t, y), color="ink", r=1.2)
    a.caption = "the means and the line"

    g = ph.Frame(b, (1988, 2022), (-2, 4), box=(0, 0, 3.0, 2.2))
    g.axes("", "", xticks=(1990, 2000, 2010, 2020), yticks=(-2, -1, 0, 1, 2, 3, 4))
    b.path([g(1988, 0), g(2022, 0)], color="muted", width=style.CTRL)
    b.label(g(1988, 4) + (0, 0.25), r"\text{residual}\;(\mu\mathrm{mol/mol})", pos="right", gap=0)
    b.label(g(2022, -2) + (0.25, 0), r"\text{year}", pos="right", gap=2)
    for t, r in zip(YEAR, RES):
        b.point(g(t, r), color="accent", r=1.4)
    b.caption = "the residuals"

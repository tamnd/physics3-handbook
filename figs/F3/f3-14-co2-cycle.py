"""F3, Chapter 14, fig:fsr-co2-cycle. The yearly cycle of CO2 at Mauna Loa and its harmonics.

(a) The 120 detrended monthly means folded into one year, against the month, with the cycle of one harmonic (dashed)
and of two harmonics (accent). With two harmonics the cycle is highest in the middle of May (3.22 umol/mol) and lowest
at the end of September (-3.54 umol/mol). (b) The amplitudes of the harmonics 1 to 4: 2.93, 0.96, 0.03 and 0.08
umol/mol (asserted in _f3_14 and here).
"""

import math

import numpy as np
from _f3_14 import CO2_H, CO2_R, T_CO2, co2_cycle

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PH = T_CO2 % 1.0
TT = np.linspace(0, 1, 1201)
C2 = co2_cycle(TT)
AMP = [math.hypot(*h) for h in CO2_H]
assert abs(C2.max() - 3.217) < 1e-3 and abs(C2.min() + 3.541) < 1e-3
assert abs(TT[C2.argmax()] * 12 - 4.53) < 0.01 and abs(TT[C2.argmin()] * 12 - 8.87) < 0.01
assert [round(a, 2) for a in AMP] == [2.93, 0.96, 0.03, 0.08]

ALT = ("Two panels. (a) Dots for the 120 detrended monthly values against the month of the year, in ten "
       "columns of points, one for each month. They rise from about 0 in January to a top of about 3 in May and "
       "fall to about minus 3.5 in September and October. A dashed sine, one harmonic, follows them roughly; the "
       "accent curve of two harmonics follows them closely, with a slow rise and a fast fall. (b) Four bars for "
       "the amplitudes of the harmonics 1 to 4: 2.93, 0.96, and two that are almost zero.")

MONTHS = [(m + 0.5) / 12 for m in range(12)]


@figure("f3-14-co2-cycle", size=(FULL, 2.4), panels=2, ratios=(1.7, 1.0), share=False, alt=ALT)
def co2_cycle_fig(a, b):
    f = ph.Frame(a, (0, 1), (-4.6, 4.6), box=(0, 0, 3.0, 1.9))
    f.axes("", "", xticks=MONTHS, yticks=(-4, -2, 0, 2, 4), xat=-4.6,
           xticklabels=tuple(str(m) for m in range(1, 13)))
    a.path([f(0, 0), f(1, 0)], color="light", width=style.GRID)
    a.label(f(0, 4.6) + (0, 0.2), r"\Delta\mathrm{CO_2}\;(\mu\mathrm{mol/mol})", pos="right", gap=2)
    a.label(f(1, -4.6) + (0.2, 0), r"\text{month}", pos="right", gap=2)
    for t, y in zip(PH, CO2_R):
        a.point(f(t, y), color="ink", r=1.0)
    f.curve((TT, co2_cycle(TT, 1)), color="ink", width=style.CTRL, dash="dashed")
    f.curve((TT, C2), color="accent", width=style.CURVE)
    a.caption = "ten years folded into one"

    g = ph.Frame(b, (0, 4.8), (0, 3.4), box=(0, 0, 1.6, 1.9))
    g.axes("", "", xticks=(1, 2, 3, 4), yticks=(0, 1, 2, 3))
    b.label(g(0, 3.4) + (0, 0.2), r"\text{amplitude}\;(\mu\mathrm{mol/mol})", pos="right", gap=2)
    b.label(g(4.8, 0) + (0.2, 0), r"n", pos="right", gap=2)
    for n, A in enumerate(AMP, start=1):
        b.region([g(n - 0.3, 0), g(n + 0.3, 0), g(n + 0.3, A), g(n - 0.3, A)], color="accent", k=0.55,
                 edge="accent", width=style.CTRL)
        b.label(g(n, A), f"{A:.2f}", pos="above", gap=2)
    b.caption = "the harmonics"

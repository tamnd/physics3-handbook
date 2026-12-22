"""F3, Chapter 14, fig:fsr-co2-record. Ten years of monthly CO2 at Mauna Loa: the trend, the cycle and the rest.

The 120 monthly means of data/F3/mauna-loa-co2, 2015 to 2024. (a) The means and the straight line of least squares,
412.74 umol/mol at the start of 2020 plus 2.458 umol/mol per year. (b) The record minus the line, with the standard
uncertainty of each month, and the yearly cycle with two harmonics. (c) The residuals, the points of (b) minus the
cycle: rms 0.53 umol/mol, against the mean uncertainty 0.23 (asserted in _f3_14).
"""

import numpy as np
from _f3_14 import C_CO2, CO2_A, CO2_B, CO2_R, CO2_RES, T_CO2, U_CO2, co2_cycle

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TT = np.linspace(2015, 2025, 2001)
assert abs(np.mean(U_CO2) - 0.228) < 1e-3 and np.abs(CO2_RES).max() < 1.4 and np.abs(CO2_R).max() < 4.5

ALT = ("Three graphs against the year, from 2015 to 2025. (a) The monthly mean of carbon dioxide, rising from 400 "
       "to 427 micromoles per mole with a yearly wiggle, and a straight line through it in the accent colour. "
       "(b) The same data minus the line: dots with small error bars that swing up and down by about 3 each year, "
       "with a smooth curve of two harmonics in the accent colour through them. (c) The dots minus the curve, the "
       "residuals, which stay between minus 1.2 and 1.4 and drift slowly from year to year.")

XT = (2015, 2017, 2019, 2021, 2023, 2025)


@figure("f3-14-co2-record", size=(FULL, 3.6), panels=3, cols=1, share=False, alt=ALT)
def co2_record(a, b, c):
    f = ph.Frame(a, (2015, 2025), (396, 430), box=(0, 0, 4.6, 0.55))
    f.axes("", "", xticks=XT, yticks=(400, 420))
    a.label(f(2015, 430) + (0.05, 0.12), r"\mathrm{CO_2}\;(\mu\mathrm{mol/mol})", pos="right", gap=2)
    a.label(f(2025, 396) + (0.2, 0), r"\text{year}", pos="right", gap=2)
    f.curve(lambda t: CO2_A + CO2_B * (t - 2020), 2015, 2025, color="accent", width=style.VECTOR)
    for t, y in zip(T_CO2, C_CO2):
        a.point(f(t, y), color="ink", r=0.7)
    a.caption = "the monthly means and the line"

    g = ph.Frame(b, (2015, 2025), (-4.5, 4.5), box=(0, 0, 4.6, 0.55))
    g.axes("", "", xticks=XT, yticks=(-4, 0, 4), xat=-4.5)
    b.path([g(2015, 0), g(2025, 0)], color="light", width=style.GRID)
    g.curve((TT, co2_cycle(TT)), color="accent", width=style.VECTOR)
    g.errorbars(T_CO2, CO2_R, yerr=U_CO2, color="ink", r=0.7, cap=1.0)
    b.caption = "the record minus the line, and the cycle"

    h = ph.Frame(c, (2015, 2025), (-2, 2), box=(0, 0, 4.6, 0.5))
    h.axes("", "", xticks=XT, yticks=(-2, 0, 2), xat=-2)
    c.path([h(2015, 0), h(2025, 0)], color="light", width=style.GRID)
    h.errorbars(T_CO2, CO2_RES, yerr=U_CO2, color="ink", r=0.7, cap=1.0)
    c.caption = "the residuals"

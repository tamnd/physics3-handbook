"""B2, Chapter 3, fig:ghg-keeling-fit, Section 4 (the Keeling curve fitted). Top: the 814 monthly means of carbon
dioxide at Mauna Loa, March 1958 to December 2025 (data/B2/keeling-curve, refs/noaagml2026), with the fit of
eq:ghg-keeling-fit by least squares, a + b tau + c tau^2 and two harmonics of the year, tau = t - 2000, and its
smooth trend a + b tau + c tau^2. Bottom: the misfit of each month, data minus fit (root mean square 0.81 umol/mol,
largest 2.4)."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_03b import CO2, FIT, MISFIT, T, TREND  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

assert len(T) == 814 and -3 < MISFIT.min() and MISFIT.max() < 3

ALT = ("Two graphs against the year, from 1958 to 2026. The upper one shows carbon dioxide in micromoles per mole, "
       "from 300 to 440. A thin line of the monthly means climbs from about 316 to about 427 and swings up and down "
       "each year. The fit follows it so closely that the two can hardly be told apart, and a dashed smooth trend "
       "runs through the middle of the swings. The lower graph shows the misfit, from -3 to 3. It wanders above and "
       "below a zero line in waves several years long and stays within about 2.4 of it.")


@figure("b2-03-keeling-fit", size=(5.3, 3.6), aspect="auto", alt=ALT)
def keeling_fit(c):
    xt = [1960, 1970, 1980, 1990, 2000, 2010, 2020]
    top = ph.Frame(c, (1958, 2026), (300, 440), box=(0, 3.7, 10, 8.4))
    top.axes("", r"C\;(\mu\mathrm{mol/mol})", "", "", xticks=xt, yticks=[300, 340, 380, 420], grid=False,
             over=(0.3, 0.3))
    top.curve((T, CO2), color="series1", width=0.5)
    top.curve((T, FIT), color="series2", width=0.4)
    top.curve((T, TREND), color="ink", width=0.9, dash="dashed")
    c.text(tuple(top(1960, 425)), "monthly means and fit", pos="right")
    c.text(tuple(top(1992, 335)), "trend", pos="right")
    c.path([top(1992.3, 337.5), top(1989, 349.5)], color="ink", width=0.4)
    low = ph.Frame(c, (1958, 2026), (-3, 3), box=(0, 0, 10, 2.4))
    low.axes("t", r"C - C_\text{fit}\;(\mu\mathrm{mol/mol})", "", "", xticks=xt, yticks=[-3, 0, 3], grid=False, over=(0.3, 0.3), xat=-3)
    c.path([low(1958, 0), low(2026, 0)], color="muted", width=0.4)
    low.curve((T, MISFIT), color="series1", width=0.5)

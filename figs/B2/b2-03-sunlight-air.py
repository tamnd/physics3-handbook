"""B2, Chapter 3, fig:ghg-sunlight-air, Section 1 (clear to sunlight). The spectrum of sunlight above the air (etr)
and on a surface tilted 37 degrees at air mass 1.5 (global), from ASTM G173 (data/B1/solar-g173, refs/astm2003),
from 0.28 to 3.0 micrometres, each averaged over bins of 10 nm so that the lines can be told apart. Over the whole
table, 0.28 to 4 micrometres, the curves hold 1347.9 and 1000.4 W/m^2, a ratio of 74 percent. The marked dips: ozone
below 0.3 micrometres, oxygen at 0.76, water vapour near 0.93, 1.13, 1.37, 1.87 and 2.67 (where carbon dioxide also
takes a part). The minima of the global column near these places lie at 761, 934, 1135, 1368, 1870 and 2670 nm."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_03 import SUN, binned, integral  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

assert round(integral(1), 1) == 1347.9 and round(integral(2), 1) == 1000.4


def dip(lo: float, hi: float) -> float:
    return min((r for r in SUN if lo <= r[0] <= hi), key=lambda r: r[2])[0]


assert [dip(750, 770), dip(900, 960), dip(1100, 1160), dip(1300, 1420), dip(1780, 1950), dip(2550, 2800)] == [
    761.0, 934.0, 1135.0, 1368.0, 1870.0, 2670.0]
ETR = binned(1, 280, 3000, 10)
GLO = binned(2, 280, 3000, 10)

ALT = ("A graph of the power of sunlight on each square metre for each nanometre, from 0 to 2.2, against the "
       "wavelength from 0.25 to 3 micrometres. The upper curve, labelled above the air, peaks near 0.45 "
       "micrometres at about 2.1 and falls smoothly to about 0.03 at 3. The lower curve, labelled at the ground, "
       "is lower everywhere and has deep dips. Labels mark ozone below 0.3, oxygen at 0.76, and water at 0.93, "
       "1.13, 1.37, 1.87 and 2.67 micrometres, where the lower curve falls nearly to zero at the last three.")


@figure("b2-03-sunlight-air", size=(5.2, 2.7), aspect="auto", alt=ALT)
def sunlight_air(c):
    ph.plot_frame(c, 0.25, 3.0, 0, 2.4, x=r"\lambda\;(\mu\mathrm{m})", y=r"E_\lambda", yunit=r"W/(m^2\,nm)",
                  xticks=[0.5, 1, 1.5, 2, 2.5, 3], xticklabels=["0.5", "1", "1.5", "2", "2.5", "3"],
                  yticks=[0, 0.5, 1, 1.5, 2], yticklabels=["0", "0.5", "1", "1.5", "2"], grid=False)
    c.curve(ETR, color="series2", width=1.0)
    c.region([(x, v) for x, v in GLO] + [(GLO[-1][0], 0), (GLO[0][0], 0)], color="series1", k=0.7)
    c.curve(GLO, color="series1", width=0.9)
    c.text((1.5, 1.3), "above the air", pos="right", color="series2")
    c.segment((1.72, 1.22), (1.72, 0.27), color="series2", width=0.4)
    c.text((0.62, 0.75), "at the ground", pos="center", color="ink", halo=True)
    c.text((0.27, 2.25), "ozone", pos="right")
    c.arrow((0.30, 2.15), (0.305, 0.7), color="ink", width=0.4)
    c.text((0.80, 1.47), "oxygen", pos="right")
    c.segment((0.765, 1.31), (0.80, 1.45), color="ink", width=0.4)
    for x, y in ((0.934, 1.18), (1.135, 0.92), (1.368, 0.65), (1.87, 0.45), (2.67, 0.3)):
        c.segment((x, y - 0.15), (x, y - 0.02), color="ink", width=0.4)
        c.text((x, y), "water", pos="above right")

"""B2, Chapter 2, fig:ebl-tsi, Section 1 (sunlight). The total solar irradiance at 1 au from 1990 to early 2025: the
monthly means of the community composite (data/A1/tsi-composite, refs/kopp2025tsi) as a thin line and the means of the
whole years from 1990 to 2024 as a thick line. The lowest yearly mean is 1361.14 W/m^2 in 1996 and the highest 1362.28
W/m^2 in 2002, a change of 1.14 W/m^2 or 0.08 percent. A dashed line marks 1361 W/m^2."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_02 import tsi_monthly, tsi_yearly  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

MON = [(t, v) for t, v in tsi_monthly() if t >= 1990]
YR = {y: v for y, v in tsi_yearly().items() if 1990 <= y <= 2024}
LO, HI = min(YR, key=YR.get), max(YR, key=YR.get)
assert (LO, round(YR[LO], 2), HI, round(YR[HI], 2)) == (1996, 1361.14, 2002, 1362.28)
assert round(YR[HI] - YR[LO], 2) == 1.14 and round(100 * (YR[HI] - YR[LO]) / 1361.7, 2) == 0.08
assert min(v for _, v in MON) > 1359.5 and max(v for _, v in MON) < 1363.5 and MON[-1][0] < 2025.3

ALT = ("A graph of the total solar irradiance in watts per square metre, with an axis from 1359 to 1364, against "
       "the year from 1990 to 2025. A thin line of monthly means and a thick line of yearly means rise and fall "
       "together in three cycles, with peaks near 1991, 2002 and 2014 and in 2024, and lows near 1996, 2008 and "
       "2019. The yearly means stay between 1361.1 and 1362.3. A dashed level line marks 1361.")


@figure("b2-02-tsi", size=(5.2, 2.3), aspect="auto", alt=ALT)
def tsi(c):
    ph.plot_frame(c, 1990, 2026, 1359, 1364, x="t", y="S_0", xunit="", yunit="W/m^2",
                  xticks=[1990, 1995, 2000, 2005, 2010, 2015, 2020, 2025],
                  yticks=[1359, 1360, 1361, 1362, 1363, 1364], grid=False)
    c.segment((1990, 1361), (2026, 1361), color="ink", dash="dashed", width=0.5)
    c.curve(MON, color="series2", width=0.5)
    c.curve([(y + 0.5, v) for y, v in sorted(YR.items())], color="series1", width=1.6)

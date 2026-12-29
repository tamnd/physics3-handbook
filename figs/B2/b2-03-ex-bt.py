"""B2, Chapter 3, fig:ghg-ex-bt, the exercises (exr:ghg-bt). The brightness temperature of the CrIS spectrum of
fig:ghg-cris (data/B2/olr-spectrum, refs/han2012cris) from 650 to 1100 cm^-1, the long-wave band of the instrument
(650 to 1095 cm^-1). The window near 900 cm^-1 is near 298 K; the band of carbon dioxide from 650 to 700 cm^-1 lies
between 212 and 224 K apart from its central peak of 249 K at 668 cm^-1; ozone falls to about 265 K near 1041."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_03 import BANDS, bt_range  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

LW = BANDS["LW"]
PEAK = max((p for p in LW if 660 <= p[0] <= 675), key=lambda p: p[2])
assert round(PEAK[0]) == 668 and round(PEAK[2]) == 249
assert 297 <= bt_range(895, 905)[1] <= 299.5

ALT = ("A graph of the brightness temperature in kelvin, from 200 to 310, against the wave number from 650 to 1100 "
       "inverse centimetres. From 650 to about 700 the curve lies low, between about 212 and 224, with one narrow "
       "spike up to about 249 near 668. It then rises steeply to near 295 by about 780, stays near 290 to 298 "
       "across the window up to about 1000, with many small dips, falls to about 265 near 1040, and rises again "
       "towards 1100.")


@figure("b2-03-ex-bt", size=(5.0, 2.6), aspect="auto", alt=ALT)
def ex_bt(c):
    ph.plot_frame(c, 650, 1100, 200, 310, x=r"\tilde\nu", xunit="cm^{-1}", y=r"T_\mathrm{b}", yunit="K",
                  xticks=[650, 700, 750, 800, 850, 900, 950, 1000, 1050, 1100],
                  yticks=[200, 220, 240, 260, 280, 300], grid=True)
    c.curve([(n, t) for n, _, t in LW], color="series1", width=0.6)

"""B2, Chapter 5, fig:bld-bins, Section 2. The hours of the season in bins of 1 K from 21 °C to 35 °C: the bars are
the standard season of ISO 16358-1, Table 3, 1817 hours (refs/iso2013cspf); the dots are the hours of 2024 at Noi
Bai, Hanoi, 6494 hours in the same range and 103 hours above 35 °C (data/B1/hanoi-weather, refs/smith2011, through
_b2_05.py). The means are 26.1 °C and 27.3 °C (asserts of _b2_05.py)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _b2_05 import HANOI, ISO  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

assert max(ISO, key=ISO.get) == 26 and max(HANOI[t] for t in range(21, 36)) == HANOI[27] == 801

ALT = ("A bar chart of hours against the outdoor temperature in bins of one degree, from 21 to 35 °C. The bars, the "
       "standard season of ISO 16358-1, rise to about 215 hours at 26 °C and fall to a few hours at 35 °C. Dots for "
       "Hanoi in 2024 lie far above the bars, rising to about 800 hours at 27 °C and still above 100 hours at "
       "35 °C.")


@figure("b2-05-bins", size=(4.55, 3.0), aspect="auto", alt=ALT)
def bins(c):
    ph.plot_frame(c, 20, 36, 0, 900, x="t", xunit="°C", y="n", yunit="h", xticks=[21, 23, 25, 27, 29, 31, 33, 35],
                  yticks=[0, 200, 400, 600, 800], grid=False)
    for t, n in ISO.items():
        c.region([(t - 0.4, 0), (t + 0.4, 0), (t + 0.4, n), (t - 0.4, n)], color="series1", k=0.55,
                 edge="series1", width=0.4)
    for t in range(21, 36):
        c.point((t, HANOI[t]), color="series2", r=2.0)
    c.text((22.4, 240), "ISO 16358-1, 1817 h", pos="above right")
    c.text((29.4, 690), "Nội Bài, 2024, 6494 h", pos="right")

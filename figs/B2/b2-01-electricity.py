"""B2, Chapter 1, fig:enu-electricity, Section 2 (one person). The electricity generated per person in the world,
Vietnam, the United States, the United Kingdom, China and India from 1985 to 2025, as a mean power in watts on a
logarithmic axis: the electricity generation per person of data/B2/owid-energy times 1000/8760. A dashed line marks
96.9 W, the power of food. The asserts check the numbers of the text."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_01 import FOOD_W, series, watts  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

KEY = "elec_per_person_kwh"
LINES = [("United States", "series1", "solid"), ("China", "series3", "solid"), ("United Kingdom", "series2", "dashed"),
         ("World", "ink", "solid"), ("Vietnam", "series5", "solid"), ("India", "series4", "dotted")]
VN = dict(series("Vietnam", KEY))
assert round(VN[1990], 1) == 15.1 and round(VN[2025]) == 348 and VN[2008] < FOOD_W < VN[2009]
assert round(watts("World", 2025, KEY)) == 441 and round(watts("United States", 2025, KEY)) == 1486
# the label of each line: above the line in a year, or after its end at 2025 (None)
LABEL = {"United States": None, "China": None, "United Kingdom": 1995, "World": 1990, "Vietnam": None, "India": None}

ALT = ("A graph of the electricity generated per person as a mean power in watts, on a logarithmic axis from 5 to "
       "3000, against the year from 1985 to 2025. The United States stays near 1500 W. The United Kingdom falls "
       "from about 600 to 480 W. China rises from about 45 W to 850 W and passes the United Kingdom in 2018. The "
       "world rises from about 230 to 440 W. Vietnam rises from 10 W to 348 W and crosses the dashed line of food, "
       "97 W, between 2008 and 2009. India rises from about 30 to 160 W.")


@figure("b2-01-electricity", size=(4.8, 2.8), aspect="auto", alt=ALT)
def electricity(c):
    lg = math.log10
    ph.plot_frame(c, 1985, 2025, lg(5), lg(3000), x="t", y="p_\\mathrm{el}", xunit="", yunit="W",
                  xticks=[1985, 1995, 2005, 2015, 2025], xticklabels=["1985", "1995", "2005", "2015", "2025"],
                  yticks=[lg(v) for v in (10, 30, 100, 300, 1000)], yticklabels=["10", "30", "100", "300", "1000"],
                  grid=False)
    c.segment((1985, lg(FOOD_W)), (2025, lg(FOOD_W)), color="ink", dash="dashed", width=0.5)
    c.text((1985.5, lg(FOOD_W)), "food", pos="above right")
    for name, col, dash in LINES:
        pts = [(y, lg(w)) for y, w in series(name, KEY) if y >= 1985]
        c.curve(pts, color=col, dash=dash, width=1.6 if name == "Vietnam" else 1.0)
        year = LABEL[name]
        if year is None:
            c.text((2025.6, pts[-1][1]), name, pos="right", color=col)
        else:
            c.text((year, dict(pts)[year] + 0.05), name, pos="above", color=col)

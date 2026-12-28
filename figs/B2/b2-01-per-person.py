"""B2, Chapter 1, fig:enu-per-person, Section 2 (one person). The primary power per person of the world, Vietnam, the
United States, the United Kingdom, China and India from 1965 to 2025, on a logarithmic axis in watts: the total energy
supply per person of data/B2/owid-energy (physical energy content) times 1000/8760. A dashed line marks 96.9 W, the
power of 2000 kcal of food a day. The asserts check the numbers of the text."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_01 import FOOD_W, series, watts  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

LINES = [("United States", "series1", "solid"), ("United Kingdom", "series2", "dashed"),
         ("China", "series3", "solid"), ("World", "ink", "solid"), ("Vietnam", "series5", "solid"),
         ("India", "series4", "dotted")]
assert round(watts("Vietnam", 1990)) == 116 and round(watts("Vietnam", 2025)) == 1467
assert abs(watts("United States", 2000) - 10647.5) < 0.5 and round(watts("United Kingdom", 2025)) == 2869
assert round(watts("China", 1990)) == 761 and round(watts("China", 2025)) == 3632
assert round(watts("India", 2025)) == 847 and abs(watts("World", 1965) - 1423.5) < 0.5
# the label of each line: above the line in a year, or after its end at 2025 (None)
LABEL = {"United States": 2010, "United Kingdom": 1985, "China": None, "World": None, "Vietnam": None, "India": None}

ALT = ("A graph of the power per person in watts on a logarithmic axis from 50 to 20 000, against the year "
       "from 1965 to 2025. The United States stays between 8000 and 10 700 W. The United Kingdom stays near "
       "5000 W until 2005 and falls to 2900 W. China rises from about 240 W to 3600 W. The world rises "
       "slowly from 1400 W to 2300 W. Vietnam stays between about 90 and 250 W until 1990 and rises to 1470 "
       "W. India rises from about 140 W to 850 W. A dashed level line at 97 W is labelled food.")


@figure("b2-01-per-person", size=(4.8, 3.0), aspect="auto", alt=ALT)
def per_person(c):
    lg = math.log10
    ph.plot_frame(c, 1965, 2025, lg(50), lg(20000), x="t", y="p", xunit="", yunit="W",
                  xticks=[1965, 1975, 1985, 1995, 2005, 2015, 2025],
                  xticklabels=["1965", "1975", "1985", "1995", "2005", "2015", "2025"],
                  yticks=[lg(v) for v in (100, 300, 1000, 3000, 10000)],
                  yticklabels=["100", "300", "1000", "3000", "10 000"], grid=False)
    c.segment((1965, lg(FOOD_W)), (2025, lg(FOOD_W)), color="ink", dash="dashed", width=0.5)
    c.text((2025, lg(FOOD_W)), "food", pos="right")
    for name, col, dash in LINES:
        pts = [(y, lg(w)) for y, w in series(name)]
        c.curve(pts, color=col, dash=dash, width=1.6 if name == "Vietnam" else 1.0)
        year = LABEL[name]
        if year is None:
            c.text((2025.8, pts[-1][1]), name, pos="right", color=col)
        else:
            c.text((year, dict(pts)[year] + 0.06), name, pos="above", color=col)

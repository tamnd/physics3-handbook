"""B2, Chapter 1, fig:enu-opening (index). The primary power of one person in 2025 in ten countries and the world,
as horizontal bars in watts: the total energy supply per person of data/B2/owid-energy (the method of physical energy
content of the Statistical Review of 2026) times 1000/8760. A dashed line marks 96.9 W, the power of 2000 kcal of
food a day. The asserts check the numbers of the text."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_01 import FOOD_W, watts  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ROWS = ["United States", "South Korea", "Japan", "China", "United Kingdom", "World", "Thailand", "Brazil", "Vietnam",
        "India", "Bangladesh"]
W = {c: watts(c, 2025) for c in ROWS}
assert [round(W[c] / 10) * 10 for c in ROWS] == [8570, 7960, 4250, 3630, 2870, 2310, 2220, 1670, 1470, 850, 370]
assert sorted(ROWS, key=lambda c: -W[c]) == ROWS

ALT = ("A horizontal bar chart of the power per person in watts for 2025, with ticks every 2000 W from 0 to "
       "8000. From top to bottom: United States 8.57 kW, South Korea 7.96 kW, Japan 4.25 kW, China 3.63 kW, "
       "United Kingdom 2.87 kW, World 2.31 kW, Thailand 2.22 kW, Brazil 1.67 kW, Vietnam 1.47 kW, India 0.85 "
       "kW and Bangladesh 0.37 kW. The World bar is dark grey and the Vietnam bar is in a second colour. A "
       "dashed vertical line near zero is labelled food, 97 W.")


@figure("b2-01-opening", size=(5.2, 3.0), aspect="auto", alt=ALT)
def opening(c):
    n = len(ROWS)
    ph.plot_frame(c, 0, 10000, 0, n + 0.8, x="p", y="", xunit="W", xticks=[0, 2000, 4000, 6000, 8000],
                  xticklabels=["0", "2000", "4000", "6000", "8000"], yticks=[], grid=False)
    for k, name in enumerate(ROWS):
        y = n - k
        col = "series2" if name == "Vietnam" else ("ink" if name == "World" else "series1")
        c.region([(0, y - 0.32), (W[name], y - 0.32), (W[name], y + 0.32), (0, y + 0.32)], color=col,
                 k=0.35 if name == "World" else 0.55, edge=col, width=0.4)
        c.text((-80, y), name, pos="left")
        c.text((W[name] + 80, y), f"{W[name] / 1000:.2f} kW", pos="right")
    c.segment((FOOD_W, 0), (FOOD_W, n + 0.55), color="ink", dash="dashed", width=0.8)
    c.text((FOOD_W + 120, n + 0.6), "food, 97 W", pos="right")

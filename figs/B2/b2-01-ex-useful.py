"""B2, Chapter 1, fig:enu-ex-useful, exr:enu-useful-vn. The final energy of the four sectors of Vietnam in 2023 from
FLOW of _b2_01.py (data/B2/vietnam-balance), with the efficiencies of the users that the chart of the Lawrence
Livermore National Laboratory for 2024 takes for the United States, to two digits (refs/llnl2026flow): industry
12.93/26.39, transport 5.94/28.29, homes 7.30/11.23 and commerce 6.17/9.49 for the sector other."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_01 import FLOW  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

E = FLOW["sector_all"]
ETA = {"industry": 12.93 / 26.39, "transport": 5.94 / 28.29, "households": 7.30 / 11.23, "other": 6.17 / 9.49}
NAMES = {"industry": "industry", "transport": "transport", "households": "homes", "other": "other"}
ORDER = ("industry", "transport", "households", "other")
assert [round(E[s], 1) for s in ORDER] == [444.5, 178.2, 123.5, 80.5]
assert [round(ETA[s], 2) for s in ORDER] == [0.49, 0.21, 0.65, 0.65]

ALT = ("A bar chart of final energy in terawatt-hours, with an axis from 0 to 500. Four bars: industry 444.5, "
       "transport 178.2, homes 123.5 and other 80.5. Above each bar is the efficiency of its users: 0.49, 0.21, "
       "0.65 and 0.65.")


@figure("b2-01-ex-useful", size=(4.0, 2.4), aspect="auto", alt=ALT)
def ex_useful(c):
    ph.plot_frame(c, 0, 4, 0, 620, x="", y="E", xunit="", yunit="TW\\,h", xticks=[],
                  yticks=[0, 100, 200, 300, 400, 500], grid=False)
    for i, s in enumerate(ORDER):
        x0, x1 = i + 0.2, i + 0.8
        c.region([(x0, 0), (x1, 0), (x1, E[s]), (x0, E[s])], color="ink", k=0.6, edge="ink", width=0.4)
        c.text((i + 0.5, E[s] + 8), f"{E[s]:.1f}", pos="above")
        c.label((i + 0.5, E[s] + 58), f"\\eta = {ETA[s]:.2f}", pos="above")
        c.text((i + 0.5, -10), NAMES[s], pos="below")

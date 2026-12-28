"""B2, Chapter 1, fig:enu-shares, Section 3 (primary, final, useful). The share of each source in the primary energy
of Vietnam in 2024, by the substitution method (the legacy file of Our World in Data, from the Statistical Review of
2025: 1476.3 TW h in all) and by the method of physical energy content (the OWID catalog, from the Review of 2026:
1258.6 TW h in all), from data/B2/owid-energy. The asserts check the numbers of the text."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_01 import SUB, num, row  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

NEW, OLD = row("Vietnam", 2024), SUB["Vietnam"]
SOURCES = ["coal", "oil", "gas", "hydro", "solar", "wind"]
TN, TO = num(NEW["energy_twh"]), num(OLD["energy_twh"])
SN = {s: 100 * num(NEW[f"{s}_energy_twh"]) / TN for s in SOURCES}
SO = {s: 100 * num(OLD[f"{s}_energy_twh"]) / TO for s in SOURCES}
assert round(TN, 1) == 1258.6 and round(TO, 1) == 1476.3
assert [round(SN[s], 1) for s in SOURCES] == [55.1, 29.1, 4.9, 7.0, 2.6, 1.0]
assert [round(SO[s], 1) for s in SOURCES] == [47.0, 26.3, 4.1, 14.7, 4.3, 2.1]

ALT = ("A horizontal bar chart of the share of each source in the primary energy of Vietnam in 2024, in percent from 0 "
       "to 60, with two bars for each source: substitution and physical energy content. Coal 47.0 and 55.1; oil 26.3 "
       "and 29.1; gas 4.1 and 4.9; hydro 14.7 and 7.0; solar 4.3 and 2.6; wind 2.1 and 1.0.")


@figure("b2-01-shares", size=(4.6, 2.9), aspect="auto", alt=ALT)
def shares(c):
    n = len(SOURCES)
    ph.plot_frame(c, 0, 66, 0, n + 0.6, x="s", y="", xunit="\\%", xticks=[0, 20, 40, 60], yticks=[], grid=False)
    for k, s in enumerate(SOURCES):
        y = n - k
        for dy, v, col in ((0.18, SO[s], "series2"), (-0.18, SN[s], "series1")):
            c.region([(0, y + dy - 0.15), (v, y + dy - 0.15), (v, y + dy + 0.15), (0, y + dy + 0.15)], color=col,
                     k=0.45, edge=col, width=0.4)
            c.text((v + 0.6, y + dy), f"{v:.1f}", pos="right")
        c.text((-0.8, y), s, pos="left")
    c.region([(30, 2.2), (32.5, 2.2), (32.5, 2.45), (30, 2.45)], color="series2", k=0.45, edge="series2", width=0.4)
    c.text((33, 2.33), "substitution", pos="right")
    c.region([(30, 1.6), (32.5, 1.6), (32.5, 1.85), (30, 1.85)], color="series1", k=0.45, edge="series1", width=0.4)
    c.text((33, 1.73), "physical energy content", pos="right")

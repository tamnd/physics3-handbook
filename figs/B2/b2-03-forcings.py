"""B2, Chapter 3, fig:ghg-forcings, Section 4 (methane and the other gases). The effective radiative forcing of each
cause from 1750 to 2019, with its 5 to 95 percent range, from the data of the report of 2021 (data/B2/ar6-erf,
refs/smith2021, refs/forster2021 p. 926): carbon dioxide 2.16, methane 0.54, nitrous oxide 0.21, the halogen gases
0.41, ozone 0.47, the aerosols -1.06 (light and clouds together), the other changes made by people (water vapour in
the stratosphere, contrails, soot on snow and the use of land) -0.01, and the sum of all changes made by people,
2.72 W/m^2."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_03b import RANGE19  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ROWS = [("co2", "carbon dioxide", "series1"), ("ch4", "methane", "series1"), ("n2o", "nitrous oxide", "series1"),
        ("other_wmghg", "halogen gases", "series1"), ("o3", "ozone", "series1"),
        ("aerosol", "aerosols", "series2"), ("chapter2_other_anthro", "other changes", "muted"),
        ("total_anthropogenic", "all made by people", "ink")]
assert all(-2 < RANGE19[k][1] and RANGE19[k][2] < 4 for k, _, _ in ROWS)
assert round(sum(RANGE19[k][0] for k, _, _ in ROWS[:-1]), 2) == round(RANGE19["total_anthropogenic"][0], 2)

ALT = ("A chart of horizontal bars of the effective radiative forcing in watts per square metre, from -2 to 4, with "
       "a thin line across each bar for its range. From the top: carbon dioxide, a long bar to about 2.2; methane, "
       "about 0.5; nitrous oxide, about 0.2; halogen gases, about 0.4; ozone, about 0.5; aerosols, a bar to the left "
       "to about -1.1 with the widest range, from about -1.7 to -0.4; other changes, almost zero; and all made by "
       "people, about 2.7, with a range from about 2.0 to 3.5.")


@figure("b2-03-forcings", size=(5.3, 2.9), aspect="auto", alt=ALT)
def forcings(c):
    n = len(ROWS)
    ph.plot_frame(c, -2, 4, 0, n + 0.3, x=r"\Delta F", xunit="W/m^2", y="", xticks=[-2, -1, 0, 1, 2, 3, 4],
                  yticks=[], grid=False)
    c.segment((0, 0), (0, n + 0.3), color="muted", width=0.5)
    for i, (key, name, col) in enumerate(ROWS):
        y = n - 0.5 - i
        best, lo, hi = RANGE19[key]
        c.region([(0, y - 0.3), (best, y - 0.3), (best, y + 0.3), (0, y + 0.3)], color=col, k=0.55)
        c.segment((lo, y), (hi, y), color="ink", width=0.7)
        for x in (lo, hi):
            c.segment((x, y - 0.12), (x, y + 0.12), color="ink", width=0.7)
        c.text((-2.1, y), name, pos="left")

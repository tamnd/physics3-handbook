"""B2, Chapter 2, fig:ebl-imbalance, Section 5 (imbalance). The net flux into the Earth at the top of the air,
rsdt - rsut - rlut, from CERES EBAF Edition 4.2 (data/B2/ceres-ebaf, refs/loeb2018) for each of the 284 months from
March 2000 to October 2023. The upper panel gives the months, from -10.35 to 10.93 W/m^2. The lower panel gives the
mean over the 12 months that end with each month, from 0.16 W/m^2 in the year to September 2002 to 2.19 W/m^2 in
the year to July 2023, on a larger scale. The dashed lines mark the mean of 2001 to 2022, 1.05 W/m^2. The text
also quotes the means of 2001 to 2011, 0.77, and of 2012 to 2022, 1.33 W/m^2."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_02 import CERES, rows  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

DATA = [(int(r["year"]), int(r["month"]), float(r["rsdt"]) - float(r["rsut"]) - float(r["rlut"]))
        for r in rows(os.path.join(CERES, "global-monthly.csv"))]
NET = [v for _, _, v in DATA]
RUN = [(DATA[i][0], DATA[i][1], sum(NET[i - 11:i + 1]) / 12) for i in range(11, len(DATA))]


def mean(y0: int, y1: int) -> float:
    vs = [v for y, _, v in DATA if y0 <= y <= y1]
    return sum(vs) / len(vs)


LOW = min(RUN, key=lambda r: r[2])
HIGH = max(RUN, key=lambda r: r[2])
assert len(DATA) == 284 and DATA[0][:2] == (2000, 3) and DATA[-1][:2] == (2023, 10)
assert round(min(NET), 2) == -10.35 and round(max(NET), 2) == 10.93
assert (LOW[0], LOW[1], round(LOW[2], 2)) == (2002, 9, 0.16)
assert (HIGH[0], HIGH[1], round(HIGH[2], 2)) == (2023, 7, 2.19)
assert round(mean(2001, 2022), 2) == 1.05 and round(mean(2001, 2011), 2) == 0.77 and round(mean(2012, 2022), 2) == 1.33
MEAN = mean(2001, 2022)

ALT = ("Two graphs of the net flux into the Earth in watts per square metre against the year, from 2000 to 2024. "
       "The upper graph, from -12 to 12, shows a line for each month that swings up and down each year by about "
       "10 either way. The lower graph, from 0 to 2.5, shows the mean over 12 months. It stays between about 0.2 "
       "and 1.3 until 2019 and rises to about 2.2 in 2023. A dashed line at 1.05 crosses each graph.")


def t(y: int, m: int) -> float:
    return y + (m - 0.5) / 12


@figure("b2-02-imbalance", size=(5.0, 3.4), aspect="auto", alt=ALT)
def imbalance(c):
    xt = [2000, 2004, 2008, 2012, 2016, 2020, 2024]
    top = ph.Frame(c, (2000, 2024), (-12, 13.5), box=(0, 4.6, 10, 8.6))
    top.axes("", "F_\\text{net}", "", "W/m^2", xticks=xt, yticks=[-10, 0, 10], grid=False, over=(0.3, 0.3), xat=-12)
    top.curve(([t(y, m) for y, m, _ in DATA], NET), color="series1", width=0.6)
    c.path([top(2000, 0), top(2024, 0)], color="muted", width=0.4)
    c.path([top(2000, MEAN), top(2024, MEAN)], color="ink", width=0.6, dash="dashed")
    c.text(top(2024, 11.3), "each month", pos="above left")
    low = ph.Frame(c, (2000, 2024), (0, 2.5), box=(0, 0, 10, 3.6))
    low.axes("t", "F_\\text{net}", "", "W/m^2", xticks=xt, yticks=[0, 0.5, 1.0, 1.5, 2.0, 2.5],
             yticklabels=["0", "0.5", "1.0", "1.5", "2.0", "2.5"], grid=False, over=(0.3, 0.3))
    low.curve(([t(y, m) for y, m, _ in RUN], [v for _, _, v in RUN]), color="series2", width=1.4)
    c.path([low(2000, MEAN), low(2024, MEAN)], color="ink", width=0.6, dash="dashed")
    c.text(low(2000.4, 2.3), "mean over 12 months", pos="right")
    c.text(low(2024, MEAN), "1.05", pos="right")
    c.text(top(2024, MEAN), "1.05", pos="right")

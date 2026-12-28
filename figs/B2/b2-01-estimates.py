"""B2, Chapter 1, fig:enu-estimates, Section 5 (estimates), ex:enu-estimates. The four estimates of the section as an
energy for each person and day, beside the means of Vietnam in 2023 from the balance (data/B2/vietnam-balance) and
the population of data/B2/owid-energy. Model values of the text: a motorbike of 2.0 L/100 km for 10 km a day with
32 MJ/L; one return flight a year of 215 kWh each way; a shower of 40 kg warmed by 15 K at 90 percent each day; an
air conditioner of 960 kWh a summer shared by four over 365 days."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_01 import POP_2023, bal  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

MOTO = 0.20 * 32 / 3.6
FLIGHT = 2 * 3600 * 43 / 3.6 / 200 / 365
SHOWER = 40 * 4.19 * 15 / 3600 / 0.90
AC = 8.0 * 120 / 4 / 365


def per_day(twh):
    return twh * 1e9 / POP_2023 / 365


ROAD, AIR, HOME = per_day(bal("Road", "total")), per_day(bal("Domestic aviation", "total")), \
    per_day(bal("Households", "electricity"))
assert [round(v, 3) for v in (MOTO, FLIGHT, SHOWER, AC)] == [1.778, 1.178, 0.776, 0.658]
assert [round(v, 2) for v in (ROAD, AIR, HOME)] == [4.18, 0.39, 2.34] and round(AIR, 3) == 0.391
ROWS = [("motorbike to school", MOTO, "road transport", ROAD), ("one return flight a year", FLIGHT,
        "domestic flights", AIR), ("a shower each day", SHOWER, "electricity at home", HOME),
        ("air conditioner, shared by four", AC, "electricity at home", HOME)]

ALT = ("A bar chart of energy for each person and day in kilowatt-hours, with an axis from 0 to 5. Four pairs of "
       "horizontal bars, each an estimate above a mean of Vietnam in 2023. Motorbike to school 1.78 against road "
       "transport 4.18. One return flight a year 1.18 against domestic flights 0.39. A shower each day 0.78 against "
       "electricity at home 2.34. Air conditioner, shared by four, 0.66 against electricity at home 2.34. A legend "
       "above names the estimate and the mean.")


@figure("b2-01-estimates", size=(5.0, 2.8), aspect="auto", alt=ALT)
def estimates(c):
    ph.plot_frame(c, 0, 5.0, 0, 9.4, x="E", y="", xunit="kW\\,h/d", yunit="", xticks=[0, 1, 2, 3, 4, 5],
                  yticks=[], grid=False)
    for i, (name, est, mean_name, mean) in enumerate(ROWS):
        y = 7.6 - i * 2.05
        c.region([(0, y), (est, y), (est, y + 0.65), (0, y + 0.65)], color="accent", k=0.55, edge="accent",
                 width=0.3)
        c.region([(0, y - 0.75), (mean, y - 0.75), (mean, y - 0.1), (0, y - 0.1)], color="muted", k=0.7,
                 edge="muted", width=0.3)
        c.text((-0.05, y + 0.32), name, pos="left")
        c.text((est + 0.05, y + 0.32), f"{est:.2f}", pos="right")
        c.text((mean + 0.05, y - 0.43), f"{mean:.2f}, {mean_name}", pos="right")
    c.region([(0.1, 8.85), (0.25, 8.85), (0.25, 9.3), (0.1, 9.3)], color="accent", k=0.55, edge="accent", width=0.3)
    c.text((0.3, 9.07), "estimate", pos="right")
    c.region([(1.9, 8.85), (2.05, 8.85), (2.05, 9.3), (1.9, 9.3)], color="muted", k=0.7, edge="muted", width=0.3)
    c.text((2.1, 9.07), "mean of Vietnam, 2023", pos="right")

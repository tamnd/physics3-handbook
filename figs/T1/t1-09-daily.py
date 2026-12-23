"""T1, Chapter 9, fig:frg-daily. A year of daily readings of one heat pump.

System 372 of heatpumpmonitor.org [@heatpumpmonitor2026], an air source heat pump with underfloor heating in
Northumberland, from data/T1/heatpumpmonitor/extract/daily-372.csv, 1 December 2025 to 30 November 2026. (a) The
coefficient heat/electricity of each day that gave at least 3 kWh of heat, against the mean outside temperature of
the day: summer days with less heat are left out, since the standing use of the controls swamps them. (b) The heat
of each day, against the day of the year. Asserted: 365 days, the year 19481 kWh of heat for 4968 kWh, the factor
3.92, and the coldest day, 5 January 2026 at -1.8 °C with 142 kWh for 54.8 kWh, a coefficient of 2.59.
"""

import datetime

from _t1_09 import hpm

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

DAYS = hpm("daily-372")
HEAT = [float(r["heat_kWh"]) for r in DAYS]
ELEC = [float(r["elec_kWh"]) for r in DAYS]
OUT = [float(r["outside_C"]) for r in DAYS]
D0 = datetime.date(2025, 12, 1)
DAY = [(datetime.date.fromisoformat(r["date"]) - D0).days for r in DAYS]
assert len(DAYS) == 365 and DAY == list(range(365))
assert (round(sum(HEAT)), round(sum(ELEC)), round(sum(HEAT) / sum(ELEC), 2)) == (19481, 4968, 3.92)
COLD = min(range(365), key=lambda i: OUT[i])
assert DAYS[COLD]["date"] == "2026-01-05" and round(OUT[COLD], 1) == -1.8
assert (round(HEAT[COLD]), round(ELEC[COLD], 1), round(HEAT[COLD] / ELEC[COLD], 2)) == (142, 54.8, 2.59)
SHOWN = [i for i in range(365) if HEAT[i] >= 3]
assert len(SHOWN) == 340
MONTHS = [0, 31, 62, 90, 121, 151, 182, 212, 243, 274, 304, 335]

ALT = ("Two graphs of one heat pump over a year. (a) Dots for the coefficient of each day, from about 2.4 to 5.3, "
       "against the mean outside temperature, from minus 2 to 25 degrees Celsius. The dots rise from about 2.6 on "
       "the coldest days to about 4.5 near 10 degrees, then spread lower again, between 3 and 4, on warm summer "
       "days. (b) Dots for the heat of each day, in kilowatt hours, against the month from December to November. "
       "The heat is near 100 to 150 a day in December and January, falls through the spring, stays near zero "
       "from June to August, and rises again in the autumn.")


@figure("t1-09-daily", size=(FULL, 2.4), panels=2, alt=ALT)
def daily(a, b):
    f = ph.Frame(a, (-5, 25), (0, 6), box=(0, 0, 2.0, 1.7))
    f.axes(r"T_\mathrm{out}", r"K_\mathrm{hp}", r"^\circ\mathrm{C}", "", xticks=[-5, 5, 15, 25], yticks=[0, 2, 4, 6], grid=True,
           over=0.12)
    for i in SHOWN:
        f.point(OUT[i], HEAT[i] / ELEC[i], color="series1", r=1.0)
    f.point(OUT[COLD], HEAT[COLD] / ELEC[COLD], color="series5", r=2.0)
    a.label(f(OUT[COLD], HEAT[COLD] / ELEC[COLD]), "2.59", pos="below", gap=3)
    a.caption = "coefficient"
    g = ph.Frame(b, (0, 365), (0, 160), box=(0, 0, 2.0, 1.7))
    ticks = [MONTHS[0], MONTHS[3], MONTHS[6], MONTHS[9]]
    g.axes("", "Q", "", r"\mathrm{kW\,h}", xticks=ticks, xticklabels=[""] * 4, yticks=[0, 40, 80, 120, 160],
           grid=True, over=0.12)
    for t, words in zip(ticks, ("Dec", "Mar", "Jun", "Sep")):
        b.text(g(t, 0), words, pos="below", gap=3)
    for i in range(365):
        g.point(DAY[i], HEAT[i], color="series1", r=1.0)
    g.point(DAY[COLD], HEAT[COLD], color="series5", r=2.0)
    b.caption = "heat of each day"

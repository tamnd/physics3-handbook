"""A1, Chapter 2, fig:ems-lod-history. The length of the day over the last 650 million years: the Devonian corals of
Wells (wells1963), 385 to 410 days a year (usually about 400) at about 390 million years ago, and the tidal
rhythmites of Elatina (williams2000), 21.9 +- 0.4 h at 620 million years ago. The solid line goes back from today at
the tidal rate of today, 2.3 ms a century, kept constant; the dashed line is the mean rate from Elatina to today,
1.22 ms a century (ex:ems-day-rate).

The corals give the day as the year of 8766 h over the number of days in it: 21.9 h for 400 days, 21.4 h to 22.8 h
for 410 and 385 days. The point is at 400 days and the bar spans 385 to 410. The program checks these numbers and
those of ex:ems-day-rate: 7560 s in 6.2e6 centuries is 1.22 ms a century; at 2.3 ms a century the day grows by
14 260 s = 3.96 h, so 620 million years ago it would have been 20.0 h long.
"""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

YEAR_H = 8766.0                          # hours in a year
RATE_NOW = 2.3e-3                        # s a century, the tidal rate of today
T_CORAL, N_CORAL = 390.0, (385, 400, 410)  # million years ago; days a year (least, usual, most)
T_ELAT, LOD_ELAT, ERR_ELAT = 620.0, 21.9, 0.4

CORAL = [YEAR_H / n for n in N_CORAL]    # hours: 22.77, 21.92, 21.38
assert [round(h, 1) for h in CORAL] == [22.8, 21.9, 21.4]
RATE_MEAN = (24 - LOD_ELAT) * 3600 / (T_ELAT * 1e4)          # s a century
assert round((24 - LOD_ELAT) * 3600) == 7560 and round(RATE_MEAN * 1e3, 2) == 1.22
assert round(RATE_NOW * T_ELAT * 1e4) == 14260 and round(RATE_NOW * T_ELAT * 1e4 / 3600, 2) == 3.96
assert round(24 - RATE_NOW * T_ELAT * 1e4 / 3600, 1) == 20.0


def lod(t: float, rate: float) -> float:
    """The length of the day in hours t million years ago, for a constant growth of `rate` seconds a century."""
    return 24 - rate * t * 1e4 / 3600


# the bar of the corals reaches both lines (as the ALT says); Elatina is well above the solid line
assert CORAL[2] < lod(T_CORAL, RATE_NOW) < CORAL[1] < lod(T_CORAL, RATE_MEAN) < CORAL[0]
assert LOD_ELAT - ERR_ELAT > lod(T_ELAT, RATE_NOW) + 1.0

X0, X1, Y0, Y1 = 0.0, 650.0, 19.0, 24.5
TS = np.linspace(X0, X1, 2)

ALT = ("A graph of the length of the day in hours, from 19 to 24.5, against the time before today, from 0 to 650 "
       "million years. A solid line starts at 24 hours today and falls to 20.0 hours at 620 million years ago: the "
       "day as it would be if it had always grown at the tidal rate of today, 2.3 milliseconds a century. A dashed "
       "line from 24 hours today to 21.9 hours at 620 million years ago is the mean rate, 1.22 milliseconds a "
       "century. The Devonian corals, at about 390 million years ago, give 21.9 hours, with a bar from 21.4 to 22.8 "
       "hours for 410 to 385 days a year; the bar reaches both lines. The tidal rhythmites of Elatina give 21.9 plus "
       "or minus 0.4 hours at 620 million years ago, at the end of the dashed line and well above the solid one.")


@figure("a1-02-lod-history", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def lod_history(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1))
    f.axes("", r"T_\mathrm{day}", "", "h", xticks=[0, 100, 200, 300, 400, 500, 600],
           yticks=[19, 20, 21, 22, 23, 24], over=(22, 0.25))
    c.text(f((X0 + X1) / 2, Y0) + (0, -0.42), "million years ago", pos="below", gap=0, color="mutedtext")
    c.path(f.pts(TS, [lod(t, RATE_NOW) for t in TS]), color="series1", width=style.CURVE)
    c.path(f.pts([0, T_ELAT], [24, LOD_ELAT]), color="series2", width=style.CURVE, dash="dashed")
    # the corals: the usual 400 days, with the bar from 410 days (short day) to 385 days (long day)
    lo, mid, hi = CORAL[2], CORAL[1], CORAL[0]
    c.path([f(T_CORAL, lo), f(T_CORAL, hi)], color="ink", width=style.CTRL)
    for y in (lo, hi):
        c.tick(f(T_CORAL, y), (1, 0), length=3.0, width=style.CTRL)
    c.point(f(T_CORAL, mid), r=2.0)
    ph.errorbars(c, [f(T_ELAT, LOD_ELAT)[0]], [f(T_ELAT, LOD_ELAT)[1]], yerr=ERR_ELAT * f.ky, r=2.0, hollow=True)
    c.text(f(T_CORAL, hi), "Devonian corals", pos="above", gap=3, halo=True)
    c.text(f(T_ELAT, LOD_ELAT + ERR_ELAT), "Elatina", pos="above", gap=3, halo=True)

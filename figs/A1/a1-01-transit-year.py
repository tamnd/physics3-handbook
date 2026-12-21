"""A1, Chapter 1, fig:sky-transit-year. The clock time (UTC+7) of the upper transit of Sirius in Hanoi for each day of
2027. It comes 3 min 56 s earlier each day and goes once round the clock in the year. A dot, every seventh day, marks a
transit at night, with the centre of the Sun below the horizon.

The transits are computed with the helper _a1_01 (the model of sims/A1/skychart): the time at which the local sidereal
time equals the right ascension of the date of Sirius, and the altitude of the Sun at that time. The program checks the
transit of 1 January against sims/A1/skychart/out/summary.json (23:58:28) and finds the dates on which the transits
move into daylight and back to night.
"""

import datetime as dt
import json
import os

import numpy as np

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

import _a1_01 as k

LAT, LON = k.PLACES["Hanoi"]
SIRIUS = k.star_by_name("Sirius")
START = k.jd(2027, 1, 1, 0)                       # midnight at the start of 1 January 2027, UTC+7
SIDEREAL = 360.98564736629                        # degrees of sidereal time in a day


def transits():
    """The upper transits of Sirius in 2027: (Julian date, clock time in hours, the Sun below the horizon)."""
    out = []
    t = START
    while True:
        ra = k.star_place(SIRIUS, t)[0]
        t = t + ((ra - k.lst(t, LON)) % 360) / SIDEREAL
        t = t + (((k.star_place(SIRIUS, t)[0] - k.lst(t, LON)) + 180) % 360 - 180) / SIDEREAL
        if t >= START + 365:
            return out
        out.append((t, (t - START) % 1 * 24, k.sun_altaz(t, LAT, LON)[0] < 0))
        t += 0.5


TR = transits()
DAYS = np.array([t - START for t, _, _ in TR])            # days since the start of the year
CLOCK = np.array([h for _, h, _ in TR])
NIGHT = np.array([n for *_, n in TR])


def date(day: float) -> dt.date:
    return dt.date(2027, 1, 1) + dt.timedelta(days=int(day))


SUMMARY = json.load(open(os.path.join(k.OUT, "summary.json")))
h, m, s = (int(v) for v in SUMMARY["sirius_transit"].split()[1].split(":"))
assert CLOCK[0] < 0.1 and abs(CLOCK[1] - (h + m / 60 + s / 3600)) * 3600 < 2      # 1 January has two transits
STEP = np.diff(CLOCK)
STEP = STEP[np.abs(STEP) < 1] * 3600                     # seconds a day, leaving out the jump at midnight
assert abs(STEP.mean() + 236) < 1.5                      # 3 min 56 s earlier each day
assert len(TR) == 366                                    # one turn of the clock: one transit more than the days
DAY_FIRST = date(DAYS[np.argmax(~NIGHT)])
DAY_LAST = date(DAYS[len(NIGHT) - 1 - np.argmax(~NIGHT[::-1])])
assert (DAY_FIRST, DAY_LAST) == (dt.date(2027, 4, 1), dt.date(2027, 10, 4))    # caption: about 1 April, early October
I_FIRST, I_LAST = int(np.argmax(~NIGHT)), len(NIGHT) - 1 - int(np.argmax(~NIGHT[::-1]))
assert round(CLOCK[I_FIRST] * 60) == 18 * 60 + 5 and round(CLOCK[I_LAST] * 60) == 5 * 60 + 53   # 18:05, 05:53
assert abs(CLOCK[-1] - 0.12) < 0.01                                               # 00:07 on 31 December

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
STARTS = [(dt.date(2027, mo, 1) - dt.date(2027, 1, 1)).days for mo in range(1, 13)] + [365]

ALT = ("A graph of the clock time of the upper transit of Sirius in Hanoi, from 00:00 to 24:00, against the date "
       "through 2027. The transit of 00:02 on 1 January is a dot at the bottom left; the next one is at 23:58 the same "
       "day, at the top left. From there the line falls by 3 minutes 56 seconds a day, about 2 hours a month, to 00:07 "
       "on 31 December. A dot every seventh day marks a transit at night. There are none from 1 April, when the "
       "transit is at 18:05, to 4 October, when it is at 05:53: then Sirius crosses the meridian in daylight.")


def clock(hh: float) -> str:
    return f"{int(hh):02d}:00"


@figure("a1-01-transit-year", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def transit_year(c):
    f = ph.Frame(c, (0, 365), (0, 24))
    f.axes("", "", xticks=STARTS, xticklabels=[""] * len(STARTS), yticks=[0, 6, 12, 18, 24],
           yticklabels=[""] * 5, over=(8, 1.2))
    for hh in (0, 6, 12, 18, 24):
        c.text(f(0, hh), clock(hh), pos="left", gap=2.6)
    for i, name in enumerate(MONTHS):
        c.text(f((STARTS[i] + STARTS[i + 1]) / 2, 0), name, pos="below", gap=2.6)
    cut = list(np.nonzero(np.diff(CLOCK) > 1)[0] + 1)
    for a, b in zip([0] + cut, cut + [len(TR)]):
        c.path(f.pts(DAYS[a:b], CLOCK[a:b]), color="accent", width=0.5)
    for i in range(0, len(TR), 7):
        if NIGHT[i]:
            c.point(f(DAYS[i], CLOCK[i]), color="accent", r=1.3)
    c.text(f(6, 25.2), "time of the transit (UTC+7)", pos="right", gap=2, color="muted")

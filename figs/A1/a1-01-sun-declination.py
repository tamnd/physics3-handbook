"""A1, Chapter 1, fig:sky-sun-declination. The declination of the Sun at 12:00 UT on each day of 2027, dec_deg of
sims/A1/skychart/out/year.csv, with the latitudes of Hanoi (21.03 N) and Ho Chi Minh City (10.82 N) dashed.

The program checks the dates of the caption and the text: zero on 20 March and 23 September (the crossing between
the values of 12:00 UT on 22 and 23 September is nearer the 23rd), +-23.44 on 21 June and 22 December, and the days
when the curve crosses the latitudes: 26 May and 18 July for Hanoi, 18 April and 25 August for Ho Chi Minh City.
"""

import numpy as np

import _a1_01 as k
from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

MONTH_DAY = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334, 365]
NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

YEAR = k.year()
DAY = np.array([r["day"] - 1 for r in YEAR])
DEC = np.array([r["dec_deg"] for r in YEAR])
DATE = [r["date"] for r in YEAR]


def crossings(level):
    """The fractional days (0 on 1 January, 12:00 UT) when the declination crosses the level."""
    d = DEC - level
    return [DAY[i] + d[i] / (d[i] - d[i + 1]) for i in range(len(d) - 1) if d[i] * d[i + 1] < 0]


def date_ut(x):
    """The date (UT) of the moment x, in days from 12:00 UT on 1 January."""
    return DATE[int(np.floor(x + 0.5))]


def date_noon(x):
    """The date of the noon in Vietnam (about 05:00 UT) nearest to the moment x."""
    return DATE[int(round(x + 7 / 24))]


LAT_HN, LAT_HCM = 21.03, 10.82
EQX = crossings(0.0)
assert [date_ut(x) for x in EQX] == ["2027-03-20", "2027-09-23"]
assert DATE[int(np.argmax(DEC))] == "2027-06-21" and round(DEC.max(), 2) == 23.44
assert DATE[int(np.argmin(DEC))] == "2027-12-22" and round(-DEC.min(), 2) == 23.44
HN, HCM = crossings(LAT_HN), crossings(LAT_HCM)
assert [date_noon(x) for x in HN] == ["2027-05-26", "2027-07-18"]
assert [date_noon(x) for x in HCM] == ["2027-04-18", "2027-08-25"]

X0, X1, Y0, Y1 = 0, 365, -28, 30

ALT = ("A graph of the declination of the Sun in degrees over the twelve months of 2027. The curve, close to a "
       "sine, starts near -23 degrees in January, crosses zero on 20 March, reaches +23.44 degrees on 21 June, "
       "crosses zero again on 23 September and reaches -23.44 degrees on 22 December. Two dashed horizontal lines "
       "mark the latitudes of Hanoi, 21.03 degrees north, and of Ho Chi Minh City, 10.82 degrees north. The curve "
       "crosses the line of Hanoi on 26 May and 18 July, and the line of Ho Chi Minh City on 18 April and 25 "
       "August.")


@figure("a1-01-sun-declination", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def sun_declination(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1))
    f.axes("", r"\delta_\odot", "", r"^\circ", xticks=MONTH_DAY, xticklabels=[""] * 13,
           yticks=[-20, -10, 0, 10, 20], over=(0.04 * (X1 - X0), 0.05 * (Y1 - Y0)))
    for m, name in enumerate(NAMES):
        c.text(f((MONTH_DAY[m] + MONTH_DAY[m + 1]) / 2, Y0), name, pos="below", gap=3, color="mutedtext")
    c.segment(f(X0, 0), f(X1, 0), color="muted", width=0.5)
    for lat, name in ((LAT_HN, "Hanoi"), (LAT_HCM, "Ho Chi Minh City")):
        c.segment(f(X0, lat), f(X1, lat), color="ink", width=0.6, dash="dashed")
        c.text(f(4, lat), name, pos="above right", gap=1.5)
    c.curve(f.pts(DAY, DEC), color="accent")
    for x in HN + HCM:
        c.point(f(x, LAT_HN if x in HN else LAT_HCM), r=1.8)
    for x, label, pos in ((EQX[0], "20 Mar", "above left"), (EQX[1], "23 Sep", "above right")):
        c.point(f(x, 0), r=2.2, color="accent")
        c.text(f(x, 0), label, pos=pos, gap=3)
    i, j = int(np.argmax(DEC)), int(np.argmin(DEC))
    c.point(f(DAY[i], DEC[i]), r=2.2, color="accent")
    c.text(f(DAY[i], DEC[i]), r"21 Jun, $+23.44^\circ$", pos="above", gap=3)
    c.point(f(DAY[j], DEC[j]), r=2.2, color="accent")
    c.text(f(DAY[j] - 6, -25.6), r"22 Dec, $-23.44^\circ$", pos="left", gap=0)

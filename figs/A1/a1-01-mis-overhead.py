"""A1, Chapter 1, fig:sky-mis-overhead. The altitude of the noon Sun, at its crossing of the meridian, on each day of
2027 in Hanoi, in Ho Chi Minh City and in Sydney.

The crossing is found with the helper, k.sun_altaz and k.lst (the formulas of skychart): from 12:00 on the clock of
the place the time is moved by the hour angle of the Sun, twice. The program checks the dates when the noon Sun is
at the zenith, 26 May and 18 July in Hanoi, 18 April and 25 August in Ho Chi Minh City, the solstice values of
summary.json (87.59 and 45.54 in Hanoi, 79.57 and 32.70 in Sydney) and that Sydney stays below 80 degrees.
"""

import numpy as np

import _a1_01 as k
from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

MONTH_DAY = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334, 365]
NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
DATES = [(m + 1, d) for m in range(12) for d in range(1, MONTH_DAY[m + 1] - MONTH_DAY[m] + 1)]
# (name, latitude, longitude, time zone, series colour, dash)
CITIES = [("Hanoi", 21.0285, 105.8542, 7, "series1", "solid"),
          ("Ho Chi Minh City", 10.8231, 106.6297, 7, "series2", "dashed"),
          ("Sydney", -33.8688, 151.2093, 10, "series3", "dotted")]


def noon(lat, lon, tz, m, d):
    """The altitude and the azimuth of the Sun at its crossing of the meridian on the date (m, d) of 2027."""
    t = k.jd(2027, m, d, 12, 0, tz=tz)
    for _ in range(3):
        ra, _ = k.sun_place(t)
        ha = (k.lst(t, lon) - ra + 180) % 360 - 180
        t -= ha / 360.9856
    return k.sun_altaz(t, lat, lon)


ALTS = {name: np.array([noon(lat, lon, tz, m, d) for m, d in DATES]) for name, lat, lon, tz, *_ in CITIES}
DAY = np.arange(len(DATES))
assert len(DAY) == 365


def zenith_dates(name):
    """The dates when the noon Sun passes the zenith: where the azimuth at the crossing flips between south and
    north, the day of the higher noon of the two."""
    alt, az = ALTS[name][:, 0], ALTS[name][:, 1]
    north = np.cos(np.radians(az)) > 0
    out = []
    for i in range(len(DAY) - 1):
        if north[i] != north[i + 1]:
            j = i if alt[i] > alt[i + 1] else i + 1
            out.append((j, "%d %s" % (DATES[j][1], NAMES[DATES[j][0] - 1])))
    return out


ZEN = {"Hanoi": zenith_dates("Hanoi"), "Ho Chi Minh City": zenith_dates("Ho Chi Minh City")}
assert [s for _, s in ZEN["Hanoi"]] == ["26 May", "18 Jul"]
assert [s for _, s in ZEN["Ho Chi Minh City"]] == ["18 Apr", "25 Aug"]
assert not zenith_dates("Sydney") and ALTS["Sydney"][:, 0].max() < 80
H = {name: ALTS[name][:, 0] for name in ALTS}
assert round(H["Hanoi"][DATES.index((6, 21))], 1) == 87.6 and round(H["Hanoi"].min(), 1) == 45.5
assert round(H["Ho Chi Minh City"][DATES.index((6, 21))], 1) == 77.4
assert round(H["Sydney"].max(), 1) == 79.6 and round(H["Sydney"].min(), 1) == 32.7

X0, X1, Y0, Y1 = 0, 365, 30, 104

ALT = ("A graph of the altitude of the noon Sun over the twelve months of 2027, from 30 to 90 degrees up the side, "
       "with a dashed line at 90 degrees for the zenith. The curve of Hanoi rises from 45.5 degrees in winter and "
       "touches 90 degrees about 26 May and 18 July, dipping a little between them to 87.6 degrees, when the noon "
       "Sun is north of the zenith. The curve of Ho Chi Minh City touches 90 degrees about 18 April and 25 August "
       "and dips to 77.4 degrees in June. The curve of Sydney goes the other way, from 32.7 degrees in June to "
       "79.6 degrees in December, and stays below 80.")


@figure("a1-01-mis-overhead", size=(WIDE, 2.8), aspect="auto", alt=ALT)
def mis_overhead(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1))
    yt = list(range(30, 91, 10))
    f.axes("", "h", "", "", xticks=MONTH_DAY, xticklabels=[""] * 13, yticks=yt,
           yticklabels=[f"{t}^\\circ" for t in yt], over=(14, 3))
    for m, name in enumerate(NAMES):
        c.text(f((MONTH_DAY[m] + MONTH_DAY[m + 1]) / 2, Y0), name, pos="below", gap=3, color="mutedtext")
    c.segment(f(X0, 90), f(X1, 90), color="muted", width=0.6, dash="dashed")
    c.text(f(X0, 90), "zenith", pos="below right", gap=1.5, color="mutedtext")
    for name, lat, lon, tz, colour, dash in CITIES:
        c.path(f.pts(DAY, H[name]), color=colour, width=1.3, dash=dash)
        c.text(f(DAY[-1], H[name][-1]), name, pos="right", gap=4, color=colour)
        for j, (i, s) in enumerate(ZEN.get(name, [])):
            c.point(f(i, 90), r=2.0, color=colour)
            side = "above left" if j == 0 else "above right"
            if name == "Hanoi":  # a second row, above the dates of Ho Chi Minh City, with a short leader
                c.segment(f(i, 90), f(i, 96), color=colour, width=0.5)
                c.text(f(i, 96), s, pos=side, gap=0.5, color=colour)
            else:
                c.text(f(i, 90), s, pos=side, gap=2, color=colour)
    j = int(np.argmax(H["Sydney"]))
    c.point(f(j, H["Sydney"][j]), r=2.0, color="series3")
    c.text(f(j, H["Sydney"][j]), r"$79.6^\circ$", pos="above left", gap=3, color="series3")

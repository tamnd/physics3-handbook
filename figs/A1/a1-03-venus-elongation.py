"""A1, Chapter 3, fig:kep-venus-elongation. How far Venus and Mercury get east and west of the Sun, seen from the
Earth, from July 2024 to December 2027: the difference of the ecliptic longitudes of the planet and the Sun, positive
when the planet is east of the Sun (in the evening sky), negative when it is west (in the morning sky). An inner
planet swings from one side of the Sun to the other and never gets farther than its greatest elongation, about 46 to
47 degrees for Venus and 18 to 28 degrees for Mercury. The greatest elongations of Venus are marked with their values.

The data: planets-2024-2027.csv and events-2010-2035.csv of data/A1/horizons-sky (JPL Horizons, DE441); the
longitude of the Sun is from the formula of Meeus (_a1_03.sun_longitude).
"""

import numpy as np

import _a1_03 as p3
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

T0 = 2460492.5                       # 2024-07-01 0h UT


def year(t):
    return 2024.5 + (np.asarray(t) - T0) / 365.25


def signed(body):
    """The difference of the ecliptic longitudes of the planet and the Sun, east positive, in degrees. It passes
    through 0 at a conjunction, where the elongation itself stays at a few degrees when the planet passes north or
    south of the Sun."""
    rs = p3.planets(body)
    t = np.array([r["jd"] for r in rs])
    dl = np.array([(p3.ecliptic_of(r["ra_j2000"], r["dec_j2000"])[0] - p3.sun_longitude(r["jd"]) + 180) % 360 - 180
                   for r in rs])
    # checks against the elongation and the side of the Sun given by Horizons
    e = np.array([r["elong_deg"] for r in rs])
    side = np.array([1 if r["flag"] == "T" else -1 for r in rs])
    assert np.all(np.abs(dl) <= e + 0.05), body
    # the flag of Horizons compares right ascensions, so near a conjunction it may give the other side
    assert np.all((np.sign(dl) == side) | (np.abs(dl) < 3.0)), body
    return t, dl


V, M = signed("Venus"), signed("Mercury")
GE = [(e["jd_ut"], e["elong_deg"], +1) for e in p3.events("Venus", "greatest east elongation")]
GW = [(e["jd_ut"], e["elong_deg"], -1) for e in p3.events("Venus", "greatest west elongation")]
GV = [g for g in GE + GW if V[0][0] <= g[0] <= V[0][-1]]
# the numbers of the text: four greatest elongations of Venus in the window, 45.9 to 47.2 degrees
assert sorted(round(g[1], 1) for g in GV) == [45.9, 45.9, 47.0, 47.2]
assert abs(V[1]).max() < 47.25 and abs(M[1]).max() < 27.9
# the curves have no jump: from one day to the next the difference moves by under 2.5 degrees
assert np.abs(np.diff(V[1])).max() < 1.7 and np.abs(np.diff(M[1])).max() < 2.5
assert str(p3.date_of(max(GV, key=lambda g: g[1])[0])) == "2025-01-10"

ALT = ("A graph of the angle of a planet east or west of the Sun, in degrees, against the date, from July 2024 to "
       "the end of 2027, with positive values east of the Sun, in the evening sky, and negative values west of it, "
       "in the morning sky. The curve of Venus swings slowly between plus and minus 47 degrees: it is east of the "
       "Sun from late 2024 to March 2025, west of it until late 2025, east again in 2026 and west in early 2027. Its "
       "four greatest elongations are marked: 47.2 degrees in January 2025, 45.9 in June 2025, 45.9 in August 2026 "
       "and 47.0 in January 2027. The curve of Mercury swings faster, about three times a year, and stays within 28 "
       "degrees of the Sun.")


@figure("a1-03-venus-elongation", size=(FULL, 2.3), aspect="auto", alt=ALT)
def venus_elongation(c):
    f = ph.Frame(c, (2024.5, 2028.0), (-58, 58))
    f.axes("", r"\Delta\lambda", "", r"^\circ", xticks=[2025, 2026, 2027, 2028],
           yticks=[-45, -30, -15, 0, 15, 30, 45])
    c.path([f(2024.5, 0), f(2028.0, 0)], color="ink", width=0.5)
    c.curve([f(x, y) for x, y in zip(year(M[0]), M[1])], color="ink", width=0.7)
    c.curve([f(x, y) for x, y in zip(year(V[0]), V[1])], color="accent", width=1.1)
    for t, e, s in GV:
        q = f(float(year(t)), float(np.interp(t, *V)))
        c.point(q, r=2.0, color="accent")
        c.label(q, f"{e:.1f}^\\circ", pos="above" if s > 0 else "below", gap=3, color="accent")
    c.text(f(2025.35, 50), "east, evening sky", pos="right", color="muted")
    c.text(f(2026.02, -50), "west, morning sky", pos="right", color="muted")
    c.text(f(2027.93, 34), "Venus", pos="above left", color="accent")
    c.text(f(2024.98, -24), "Mercury", pos="below")

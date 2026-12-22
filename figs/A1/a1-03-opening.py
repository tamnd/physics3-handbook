"""A1, Chapter 3, fig:kep-opening. The retrograde loop of Mars from 1 October 2024 to 31 May 2025 among the bright
stars of Gemini, Cancer and Leo: a map of the sky in right ascension and declination (J2000), east on the left.

The places of Mars come from data/A1/horizons-sky (planets-2024-2027.csv, JPL Horizons at 12:00 UT); the stars from
the Bright Star Catalogue (data/A1/bright-stars). The open cluster M44, the Beehive, is at 8 h 40.4 min, +19 40'
(J2000). Mars stops in right ascension on 7 December 2024 and on 24 February 2025, and it is at opposition on
16 January 2025 (events-2010-2035.csv).
"""

import math
from datetime import date

import numpy as np

import _a1_01 as k
import _a1_03 as p3
from phb.figlib import FULL, figure

U = 10.0                       # degrees of the sky in one unit of the drawing
RA0, DEC0 = 125.0, 20.0        # the centre of the map
CD = math.cos(math.radians(DEC0))
RA_MIN, RA_MAX, DEC_MIN, DEC_MAX = 98.0, 148.0, 14.0, 33.0

MARS = [r for r in p3.planets("Mars") if date(2024, 10, 1) <= r["date"] <= date(2025, 5, 31)]
RA = p3.unwrap([r["ra_j2000"] for r in MARS])
DEC = np.array([r["dec_j2000"] for r in MARS])

# the two stationary points: where the right ascension stops and turns
ST = [i for i in range(1, len(RA) - 1) if (RA[i] - RA[i - 1]) * (RA[i + 1] - RA[i]) <= 0]
assert [MARS[i]["date"] for i in ST] == [date(2024, 12, 7), date(2025, 2, 24)]
assert abs(RA[ST[0]] - 128.94) < 0.01 and abs(RA[ST[1]] - 108.57) < 0.01
assert abs((RA[ST[0]] - RA[ST[1]]) - 20.4) < 0.05          # the loop spans about 20 degrees of right ascension
OPP = [e for e in p3.events("Mars", "opposition") if date(2025, 1, 1) <= p3.date_of(e["jd_ut"]) <= date(2025, 2, 1)]
assert len(OPP) == 1 and p3.date_of(OPP[0]["jd_ut"]) == date(2025, 1, 16)
I_OPP = [r["date"] for r in MARS].index(date(2025, 1, 16))
# the nearest approach to the Earth, 0.642 au on 12 January 2025
near = min(MARS, key=lambda r: r["delta_au"])
assert near["date"] == date(2025, 1, 12) and abs(near["delta_au"] - 0.642) < 0.001

STARS = ["Castor", "Pollux", "Alhena"]
M44 = (130.10, 19.67)

ALT = ("A map of the sky in right ascension, from about 6 h 30 min on the right to 9 h 50 min on the left, and in "
       "declination, from 14 to 33 degrees, with east on the left. The bright stars Castor and Pollux are at the "
       "top, Alhena at the lower right, and the Beehive cluster at the left. The dashed ecliptic crosses the map "
       "from the lower left to the right. The path of Mars, from 1 October 2024 to 31 May 2025, comes in from the "
       "right, moves east to a stop on 7 December 2024 near the Beehive, turns back west through the opposition of "
       "16 January 2025 to a second stop on 24 February 2025 below Pollux, and then moves east again, past the "
       "Beehive. The first day of each month is a dot.")


def xy(ra, dec):
    """The point of the map of a place of the sky: east (larger right ascension) to the left."""
    return (-(ra - RA0) * CD / U, (dec - DEC0) / U)


@figure("a1-03-opening", size=(FULL, 2.3), alt=ALT)
def opening(c):
    # the grid: the hours of right ascension and the declinations 10, 20 and 30 degrees
    for h in (7, 8, 9):
        c.path([xy(15 * h, DEC_MIN), xy(15 * h, DEC_MAX)], color="light", width=0.4)
        c.label(xy(15 * h, DEC_MIN), rf"{h}\,\mathrm{{h}}", pos="below", gap=2)
    for d in (15, 20, 25, 30):
        c.path([xy(RA_MIN, d), xy(RA_MAX, d)], color="light", width=0.4)
        c.label(xy(RA_MIN, d), rf"{d}^\circ", pos="right", gap=2)
    c.path([xy(RA_MIN, DEC_MIN), xy(RA_MAX, DEC_MIN), xy(RA_MAX, DEC_MAX), xy(RA_MIN, DEC_MAX)],
           color="ink", width=0.5, closed=True)
    # the ecliptic
    pts = []
    for lam in np.linspace(85, 160, 151):
        ra, dec = p3.ecliptic_radec(lam)
        if RA_MIN <= ra <= RA_MAX and DEC_MIN <= dec <= DEC_MAX:
            pts.append(xy(ra, dec))
    k.ecliptic(c, pts)
    c.text(xy(111.0, 18.8), "ecliptic", pos="right", gap=0, color="accent")
    # the stars
    for name in STARS:
        s = k.star_by_name(name)
        q = xy(s["ra_deg"], s["dec_deg"])
        k.star(c, q, s["vmag"])
        c.text(q, name, pos="left" if name == "Pollux" else "right", gap=k.star_r(s["vmag"]) + 1.8)
    # the Beehive: a small group of faint dots
    q = np.array(xy(*M44))
    for a in range(0, 360, 60):
        c.point(q + 0.05 * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]), r=0.5)
    end = xy(131.5, 15.9)
    c.segment(q, end, color="muted", width=0.4)
    c.text(end, "Beehive (M44)", pos="below", gap=1.5)
    # the path of Mars
    track = [xy(a, d) for a, d in zip(RA, DEC)]
    c.curve(track, color="accent")
    c.path(track[-12:], color="accent", width=1.2, arrow="->")
    dates = [r["date"] for r in MARS]
    for i, r in enumerate(MARS):
        if r["date"].day == 1:
            c.point(track[i], r=1.8, color="accent")
    # the names of the months: above the branch of December to February, below the branch of October to December
    for m, y, pos in ((10, 2024, "below"), (11, 2024, "below"), (1, 2025, "above"), (2, 2025, "above")):
        c.text(track[dates.index(date(y, m, 1))], f"1 {p3.MONTHS[m - 1]}", pos=pos, gap=3)
    # 1 April, on the middle branch: by a leader line to the empty sky below
    q = track[dates.index(date(2025, 4, 1))]
    end = xy(114.0, 17.6)
    c.segment(q, end, color="muted", width=0.4)
    c.text(end, "1 Apr", pos="below", gap=1.5)
    q = track[dates.index(date(2025, 5, 1))]
    end = xy(123.0, 17.6)
    c.segment(q, end, color="muted", width=0.4)
    c.text(end, "1 May", pos="below", gap=1.5)
    c.point(track[ST[0]], r=2.2, color="accent", hollow=True)
    c.text(track[ST[0]], "stops, 7 Dec 2024", pos="left", gap=4)
    c.point(track[ST[1]], r=2.2, color="accent", hollow=True)
    c.text(track[ST[1]], "stops, 24 Feb 2025", pos="above right", gap=3)
    c.point(track[I_OPP], r=2.4, color="ink")
    end = xy(133.0, 27.6)
    c.segment(track[I_OPP], end, color="muted", width=0.4)
    c.text(end, "opposition, 16 Jan 2025", pos="left", gap=1.5)
    k.compass(c, (xy(RA_MAX, DEC_MAX)[0] + 0.45, xy(RA_MAX, DEC_MAX)[1] - 0.25))

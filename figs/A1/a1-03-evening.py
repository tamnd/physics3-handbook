"""A1, Chapter 3, fig:kep-evening. The sky of Hanoi at 19:00 (UTC+7) on 22 January 2025, as a dome seen from below:
the zenith at the centre, the horizon a circle, north at the top and east on the left. Four planets are up, all near
the ecliptic: Venus and Saturn low in the west-south-west, Jupiter high in the east, Mars lower in the east. The Sun is
18.5 degrees below the horizon in the west-south-west.

The planets are from data/A1/horizons-sky (planets-2024-2027.csv, 12:00 UT, which is 19:00 in Hanoi), precessed to the
date with the helper _a1_01; the stars from the Bright Star Catalogue; the ecliptic of the date with the obliquity of
the helper.
"""

import math

import numpy as np

import _a1_01 as k
import _a1_03 as p3
from datetime import date
from phb.figlib import WIDE, figure

LAT, LON = k.PLACES["Hanoi"]
D = date(2025, 1, 22)
T = k.jd(2025, 1, 22, 19)
LST = k.lst(T, LON)
assert abs(T - p3.jd_of(D)) < 1e-9          # 19:00 in Hanoi is 12:00 UT, the hour of the rows


def place(ra, dec):
    """The altitude and azimuth now of a place of the date."""
    return k.altaz(LST - ra, dec, LAT)


PLANETS = {}
for b in ("Venus", "Saturn", "Jupiter", "Mars", "Mercury"):
    r = p3.at(b, D)
    PLANETS[b] = place(*k.precess(r["ra_j2000"], r["dec_j2000"], T))
SUN = k.sun_altaz(T, LAT, LON)
# the numbers of the text
assert abs(PLANETS["Venus"][0] - 28.1) < 0.1 and abs(PLANETS["Saturn"][0] - 25.0) < 0.1
assert abs(PLANETS["Jupiter"][0] - 69.4) < 0.1 and abs(PLANETS["Mars"][0] - 27.7) < 0.1
assert PLANETS["Mercury"][0] < -25                        # Mercury is down, in the morning sky
assert abs(SUN[0] + 18.5) < 0.1 and 250 < SUN[1] < 260
assert p3.at("Venus", D)["flag"] == "T" and p3.at("Mars", D)["flag"] == "T"

ALT = ("A round map of the whole sky of Hanoi at 19:00 on 22 January 2025, seen from below: the zenith at the centre, "
       "the horizon the circle, with north at the top, east on the left, south at the bottom and west on the right. "
       "The bright stars are dots. The dashed ecliptic rises from the west-south-west horizon, passes close to the "
       "zenith and comes down to the east-north-east horizon. Four planets lie on it: Venus and Saturn close "
       "together, 28 and 25 degrees up in the west-south-west; Jupiter 69 degrees up in the east, near Aldebaran; "
       "and Mars 28 degrees up in the east-north-east, near Pollux. Outside the circle in the west-south-west is "
       "the Sun, 18.5 degrees below the horizon.")


@figure("a1-03-evening", size=(WIDE, 3.3), alt=ALT)
def evening(c):
    c.circle((0, 0), 1.0, color="ink", width=k.HORIZON)
    for a in (30, 60):
        c.circle((0, 0), (90 - a) / 90, color="light", width=0.4)
    for az, word in ((0, "N"), (90, "E"), (180, "S"), (270, "W")):
        q = np.array(k.dome(0, az))
        c.text(q * 1.08, word, pos="center")
    for s in k.stars():
        alt, az = k.star_altaz(s, T, LAT, LON)
        if alt > 0:
            k.star(c, k.dome(alt, az), s["vmag"])
            if s["name"] in ("Sirius", "Aldebaran", "Pollux"):
                pos = {"Sirius": "left", "Aldebaran": "below right", "Pollux": "above left"}[s["name"]]
                c.text(k.dome(alt, az), s["name"], pos=pos, gap=k.star_r(s["vmag"]) + 1.5, color="muted")
    # the ecliptic of the date above the horizon
    pts = []
    for lam in np.linspace(0, 360, 721):
        alt, az = place(*k.sun_radec(lam))
        pts.append((alt, az))
    run = []
    for alt, az in pts + pts[:1]:
        if alt >= 0:
            run.append(k.dome(alt, az))
        elif run:
            if len(run) > 1:
                k.ecliptic(c, run)
            run = []
    if len(run) > 1:
        k.ecliptic(c, run)
    for name, pos, gap in (("Venus", "above", 7.0), ("Saturn", "below left", 3.5), ("Jupiter", "above right", 3.5),
                           ("Mars", "below", 3.5)):
        alt, az = PLANETS[name]
        q = k.dome(alt, az)
        c.circle(q, 0.028, color="accent", width=0.6, fill="accent")
        c.text(q, name, pos=pos, gap=gap)
    # the Sun below the horizon, outside the circle in its direction
    alt, az = SUN
    u = np.array(k.dome(0, az))
    k.sun(c, u * 1.3, r=0.04, ray=0.03)
    c.text(u * 1.3, "Sun, 18.5° down", pos="below", gap=6)
    c.point((0, 0), r=1.0, color="muted")

"""A1, Chapter 9, fig:die-crab-1054. Where the guest star of 1054 stood: a chart of Taurus with the stars of V <= 4.6
from the Bright Star Catalogue (hoffleit1991), in data/A1/taurus-stars, and the Crab Nebula (M1) at the place of
the Crab pulsar in Gaia DR3 (data/A1/jwst-images/extract/gaia-targets.csv), RA 83.633 deg, Dec +22.014 deg (J2000).

The chart is a gnomonic projection about RA 71 deg, Dec +19 deg, with north up and east to the left, as the sky is
seen from the northern hemisphere when one faces south. Grey lines are RA 4, 5 and 6 hours and Dec +10, +20 and +30
degrees. The size of a dot grows with the brightness of the star. The program checks that the Crab Nebula is 1.0 to
1.2 degrees from zeta Tauri (the Song record puts the guest star south-east of Tianguan, zeta
Tau, while the Crab lies north-west of it: stephenson2002 discusses this; the caption, not the chart, tells
it).
"""

import math
import os

from phb.figlib import WIDE, figure, style

from _a1_09 import DATA, rows

STARS = rows(os.path.join(DATA, "taurus-stars", "extract", "taurus-stars.csv"))
GAIA = {r["object"]: r for r in rows(os.path.join(DATA, "jwst-images", "extract", "gaia-targets.csv"))}
CRAB = (float(GAIA["Crab pulsar"]["ra_icrs"]), float(GAIA["Crab pulsar"]["dec_icrs"]))
HR = {int(s["hr"]): s for s in STARS}
ALDEBARAN, ELNATH, ZETA, ALCYONE, BETELGEUSE = (HR[n] for n in (1457, 1791, 1910, 1165, 2061))
A0, D0 = 71.0, 19.0


def sep(a1, d1, a2, d2) -> float:
    """The angle between two directions on the sky, in degrees."""
    r = math.radians
    c = (math.sin(r(d1)) * math.sin(r(d2)) + math.cos(r(d1)) * math.cos(r(d2)) * math.cos(r(a1 - a2)))
    return math.degrees(math.acos(min(1.0, c)))


def P(ra: float, dec: float):
    """The gnomonic projection about (A0, D0) in degrees, east (larger RA) to the left."""
    r = math.radians
    a, d, d0 = r(ra - A0), r(dec), r(D0)
    cc = math.sin(d0) * math.sin(d) + math.cos(d0) * math.cos(d) * math.cos(a)
    x = math.cos(d) * math.sin(a) / cc
    y = (math.cos(d0) * math.sin(d) - math.sin(d0) * math.cos(d) * math.cos(a)) / cc
    return (-math.degrees(x), math.degrees(y))


assert 1.0 < sep(*CRAB, ZETA["ra_deg"], ZETA["dec_deg"]) < 1.2
assert ALDEBARAN["vmag"] < 1 and ELNATH["vmag"] < 2 and BETELGEUSE["vmag"] < 1
assert CRAB[0] < ZETA["ra_deg"] and CRAB[1] > ZETA["dec_deg"]   # north-west of zeta Tau in J2000

ALT = ("A star chart of Taurus, north up and east to the left, with grey lines of right ascension 4, 5 and 6 hours "
       "and declination plus 10, 20 and 30 degrees. Aldebaran, the brightest dot, sits in the middle with the V of "
       "the Hyades. The Pleiades are a knot of dots at the upper right. Elnath is at the upper left and Betelgeuse "
       "at the lower left. A small ring marks the Crab Nebula, about one degree from zeta Tauri, the tip of the "
       "lower horn of the bull.")


def size(v: float) -> float:
    return 0.55 + 0.5 * (4.8 - v)


@figure("a1-09-crab-1054", size=(WIDE, 3.0), alt=ALT)
def crab_1054(c):
    c.view(P(92.5, 19)[0], P(48.5, 19)[0], P(71, 3.0)[1], P(71, 33)[1])
    for dec in (10, 20, 30):
        c.path([P(ra / 2, dec) for ra in range(98, 186)], color="light", width=style.CONSTR)
        c.text(P(49, dec), rf"$+{dec}^\circ$", pos="right", gap=1, color="muted")
    for h in (4, 5, 6):
        c.path([P(15 * h, d / 2) for d in range(11, 67)], color="light", width=style.CONSTR)
        c.text(P(15 * h, 5.5), rf"${h}^\mathrm{{h}}$", pos="below", gap=1.5, color="muted")
    for s in STARS:
        c.point(P(s["ra_deg"], s["dec_deg"]), color="ink", r=size(s["vmag"]))
    c.text(P(ALDEBARAN["ra_deg"], ALDEBARAN["dec_deg"]), "Aldebaran", pos="below", gap=4)
    c.text(P(ELNATH["ra_deg"], ELNATH["dec_deg"]), "Elnath", pos="above", gap=3)
    c.text(P(BETELGEUSE["ra_deg"], BETELGEUSE["dec_deg"]), "Betelgeuse", pos="above", gap=4)
    c.text(P(ZETA["ra_deg"], ZETA["dec_deg"]), r"$\zeta$ Tauri", pos="below", gap=3)
    c.text(P(55.6, 24.2), "Pleiades", pos="above", gap=6)
    p = P(*CRAB)
    c.circle(p, 0.45, color="accent", width=style.CURVE)
    q = (p[0] + 0.3, p[1] + 3.2)
    c.path([(p[0] + 0.1, p[1] + 0.5), q], color="accent", width=style.CTRL)
    c.text(q, "Crab Nebula (M1)", pos="above", gap=1, color="accent")

"""A1, Chapter 1, fig:sky-crux. Finding the south celestial pole from Crux and the pointers, on the sky of
1 January 2027 (the places of the date).

The map is centred on the south celestial pole of the date, in the azimuthal equidistant projection (the distance from
the pole is true to scale), turned so that Crux lies to the left (east) of the pole, as it does facing south when the
local sidereal time is 6.5 h. The long bar of Crux, the great circle from Gacrux through Acrux, is carried on for four
and a half lengths (ticks at each length) and ends 2.7 degrees from the pole. The great circle through the middle of
the pointers, alpha and beta Centauri, at right angles to the line joining them, meets the bar 2.9 degrees from the
pole. sigma Octantis is 1.2 degrees from the pole. All the lines are great circles worked out from the star vectors.
The stars are those of the Bright Star Catalogue extract (data/A1/bright-stars), placed with the helper _a1_01.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure

import _a1_01 as k

U = 10.0                  # degrees in one unit of the drawing
T = k.jd(2027, 1, 1, 20)  # the date of the places
L0 = 6.5 * 15             # the sidereal time of the view: Crux east of the pole
BOX = (-37.0, 7.0, -17.0, 8.0)   # the stars drawn, in degrees about the pole

STARS = [dict(s, label=s["name"] or s["bayer"]) for s in k.stars()]
BY = {s["label"]: s for s in STARS}
POLE = np.array([0.0, 0.0, -1.0])


def unit(s):
    ra, dec = (math.radians(a) for a in k.star_place(s, T))
    return np.array([math.cos(dec) * math.cos(ra), math.cos(dec) * math.sin(ra), math.sin(dec)])


def ang(a, b):
    return math.degrees(math.acos(max(-1.0, min(1.0, float(a @ b)))))


def norm(v):
    return v / np.linalg.norm(v)


def where(v):
    """The place of a direction on the map, in units: west of the pole (larger hour angle) on the right."""
    ra = math.degrees(math.atan2(v[1], v[0]))
    p = 90 + math.degrees(math.asin(max(-1.0, min(1.0, v[2]))))
    h = math.radians(L0 - ra)
    return p * math.sin(h) / U, p * math.cos(h) / U


def great(a, toward, s):
    """The point s degrees from a along the great circle toward the direction toward."""
    e = norm(toward - (toward @ a) * a)
    r = math.radians(s)
    return math.cos(r) * a + math.sin(r) * e


# the bar of Crux: Gacrux through Acrux, carried on for four and a half lengths
G, A = unit(BY["Gacrux"]), unit(BY["Acrux"])
LEN = ang(G, A)
P1 = great(A, great(G, A, LEN + 1.0), 4.5 * LEN)   # 4.5 lengths on from Acrux
BAR_N = norm(np.cross(G, A))                      # the pole of the great circle of the bar

# the pointers: the great circle through their middle at right angles to the line joining them
AC, BC = unit(BY["Alpha Centauri"]), unit(BY["Hadar"])
MID = norm(AC + BC)
PTR_N = norm(np.cross(AC, BC))                    # lies on the bisecting great circle
BIS_N = norm(np.cross(MID, PTR_N))                # the pole of the bisecting great circle
P2 = norm(np.cross(BAR_N, BIS_N))
if P2 @ POLE < 0:
    P2 = -P2
SIG = unit(BY["Polaris Australis"])

# the numbers of the text and of the caption
assert abs(LEN - 6.0) < 0.05                       # the bar is 6.0 degrees long
assert abs(4.5 * LEN - 27) < 0.1                   # four and a half lengths, about 27 degrees
assert abs(ang(P1, POLE) - 2.68) < 0.005           # the end of the bar: 2.7 degrees from the pole
assert abs(ang(P2, POLE) - 2.855) < 0.005          # where the two lines meet: 2.9 degrees from the pole
assert abs(ang(SIG, POLE) - 1.16) < 0.005          # sigma Octantis: 1.2 degrees from the pole
assert round(BY["Polaris Australis"]["vmag"], 1) == 5.5      # of magnitude 5.5
assert abs(float(BIS_N @ (AC - BC))) > 0.99 * np.linalg.norm(AC - BC)   # at right angles to the pointers
assert where(A)[0] < -2.0 and where(AC)[0] < -1.5  # Crux and the pointers east (left) of the pole

ALT = ("A map of the sky about the south celestial pole, marked by a cross, with east on the left. Crux is on the "
       "left. A dashed line carries the long bar of Crux, from Gacrux through Acrux, on for four and a half lengths "
       "of 6.0 degrees, about 27 degrees, with a tick at each length; it ends 2.7 degrees from the pole. A second "
       "dashed line starts at right angles from the middle of the pointers, alpha and beta Centauri, below left, and "
       "meets the first 2.9 degrees from the pole. The faint star sigma Octantis, of magnitude 5.5, lies 1.2 degrees "
       "from the pole.")

# the names: the position of the words
NAMES = {"Acrux": "below", "Gacrux": "left", "Mimosa": "below left"}
MATH = {"Alpha Centauri": (r"\alpha\ \mathrm{Cen}", "below left"), "Hadar": (r"\beta\ \mathrm{Cen}", "above left")}


def inside(v):
    x, y = where(v)
    return BOX[0] / U <= x <= BOX[1] / U and BOX[2] / U <= y <= BOX[3] / U


@figure("a1-01-crux", size=(WIDE, 2.6), alt=ALT)
def crux(c):
    # the guide lines first, the stars over them
    bar = [where(great(A, great(G, A, LEN + 1.0), s)) for s in np.linspace(0, 4.5 * LEN, 271)]
    c.path(bar, color="accent", width=0.6, dash="dashed")
    for i in range(1, 5):
        q = great(A, great(G, A, LEN + 1.0), i * LEN)
        c.segment(where(norm(q + 0.007 * BAR_N)), where(norm(q - 0.007 * BAR_N)), color="accent", width=0.6)
    to_pole = great(MID, P2, 1.0)
    bis = [where(great(MID, to_pole, s)) for s in np.linspace(0, ang(MID, P2) + 2.0, 241)]
    c.path(bis, color="accent", width=0.6, dash="dashed")
    # the square of the right angle at the middle of the pointers
    e1, e2 = norm(great(MID, AC, 1.0) - MID), norm(to_pole - MID)
    d = math.radians(1.0)
    sq = [norm(MID + d * e1), norm(MID + d * (e1 + e2)), norm(MID + d * e2)]
    c.path([where(v) for v in sq], color="accent", width=0.5)
    # the lines of the stars
    c.segment(where(G), where(A), color="ink", width=0.8)
    c.segment(where(unit(BY["Mimosa"])), where(unit(BY["Del Cru"])), color="muted", width=0.5)
    c.segment(where(AC), where(BC), color="muted", width=0.5)
    for s in STARS:
        v = unit(s)
        if inside(v):
            k.star(c, where(v), s["vmag"])
    for n, pos in NAMES.items():
        c.text(where(unit(BY[n])), n, pos=pos, gap=k.star_r(BY[n]["vmag"]) + 1.8, halo=True)
    for n, (lab, pos) in MATH.items():
        c.label(where(unit(BY[n])), lab, pos=pos, gap=k.star_r(BY[n]["vmag"]) + 1.8, halo=True)
    c.label(where(SIG), r"\sigma\ \mathrm{Oct}", pos="above right", gap=2.5, halo=True)
    for p, q in (((-0.06, 0), (0.06, 0)), ((0, -0.06), (0, 0.06))):
        c.segment(p, q, color="ink", width=1.0)
    cr = [where(unit(BY[n])) for n in ("Acrux", "Mimosa", "Gacrux", "Del Cru")]
    c.text((sum(p[0] for p in cr) / 4, max(p[1] for p in cr)), "Crux", pos="above", gap=6, halo=True)
    c.text((BOX[0] / U, BOX[2] / U), "east", pos="above right", halo=True)
    c.text((BOX[1] / U, BOX[2] / U), "west", pos="above left", halo=True)

"""A1, Chapter 3, fig:kep-lab-setup. The set-up of the lab lab:kep-jupiter-mass and a sketch of one night.

(a) Binoculars on a tripod, with a phone clamp, pointed at Jupiter; not to scale. (b) What the binoculars show on
11 February 2027 at 15:00 UT (22:00 in Hanoi), with east on the left, as on a map of the sky: the disk
of Jupiter and its four large moons, which lie on one tilted line. The places are the offsets of the extract
jupiter-moons-2027.csv of data/A1/horizons-sky (JPL Horizons), in units of the angular diameter of Jupiter of that
day (45.2 arc seconds): Io 2.3 east, Europa 3.3 west, Ganymede 5.0 east, Callisto 12.9 east, measured along the
line. The sketch is turned so that the line of the moons, tilted by 21 degrees, is level. The ruler gives the distance along the line in diameters of Jupiter.
"""

import csv
import math
import os

import numpy as np

import _a1_01 as k
import _a1_03 as p3
from phb.figlib import FULL, figure, tint
from phb.figlib import physics as ph

T = "2027-Feb-11 15:00"
PATH = os.path.join(p3.HS, "jupiter-moons-2027.csv")
ROWS = [r for r in csv.DictReader(line for line in open(PATH, encoding="utf-8") if not line.startswith("#"))]
D = [float(r["diam_arcsec"]) for r in ROWS if r["body"] == "Jupiter" and r["date_ut"] == T[:11] + " 00:00"][0]
MOONS = {}
for r in ROWS:
    if r["date_ut"] == T and r["body"] != "Jupiter":
        MOONS[r["body"]] = (float(r["x_arcsec"]) / D, float(r["y_arcsec"]) / D)
SIGNED = {n: math.copysign(math.hypot(x, y), x) for n, (x, y) in MOONS.items()}
# the line of the moons is tilted by about 21 degrees to the east-west line; the sketch turns it level, and keeps
# the small offset of each moon across the line
ANG = math.atan2(MOONS["Callisto"][1], MOONS["Callisto"][0])
TILT = {n: -x * math.sin(ANG) + y * math.cos(ANG) for n, (x, y) in MOONS.items()}
assert 20 < abs(math.degrees(ANG)) < 22 and all(abs(v) < 0.1 for v in TILT.values())
# the numbers of the caption
assert round(D, 1) == 45.2
assert [round(SIGNED[n], 1) for n in ("Io", "Europa", "Ganymede", "Callisto")] == [2.3, -3.3, 5.0, 12.9]

ALT = ("Two panels. (a) A side view, not to scale: binoculars on a small tripod with a phone clamp, pointed up at "
       "Jupiter, with an observer beside them. (b) A sketch of the view on 11 February 2027 at 22:00 in Hanoi, "
       "with north up and east on the left: the disk of Jupiter and four dots on one level line, Callisto "
       "far to the east at 12.9 diameters of Jupiter, Ganymede at 5.0 and Io at 2.3 east, and Europa at 3.3 west. "
       "A ruler below is marked in diameters of Jupiter from 14 east to 6 west.")


def setup(c):
    ph.ground(c, -0.4, 2.6, 0.0)
    top = np.array([1.2, 1.15])
    for dx in (-0.45, 0.0, 0.45):
        c.segment(top, (top[0] + dx, 0.0), color="ink", width=0.9)
    alt = 50.0
    u = np.array([math.cos(math.radians(alt)), math.sin(math.radians(alt))])
    n = np.array([-u[1], u[0]])
    b0 = top + 0.08 * n - 0.15 * u
    body = [b0, b0 + 0.55 * u, b0 + 0.55 * u + 0.2 * n, b0 + 0.2 * n]
    c.path(body, closed=True, color="ink", width=0.9, fill="white")
    c.path([b0 + 0.55 * u - 0.02 * n, b0 + 0.68 * u - 0.03 * n, b0 + 0.68 * u + 0.23 * n,
            b0 + 0.55 * u + 0.22 * n], closed=True, color="ink", width=0.9, fill="white")
    c.segment(top, b0 + 0.1 * u, color="ink", width=1.4)
    c.text(b0 + 0.68 * u, "binoculars", pos="right", gap=4)
    c.text((top[0] + 0.45, 0.45), "tripod", pos="right", gap=3)
    star = top + 1.75 * u
    c.segment(b0 + 0.7 * u + 0.1 * n, star - 0.08 * u, color="accent", width=0.5, dash="dashed")
    c.point(star, r=2.2)
    c.text(star, "Jupiter", pos="right", gap=4)
    ph.person(c, (0.15, 0.0), h=1.6, arm=-30)
    k.not_to_scale(c, (1.1, -0.3), pos="center")
    c.view(-0.5, 2.9, -0.45, 2.6)
    c.caption = "the set-up"


def sketch(c):
    x0, x1 = -14.5, 6.5                       # east on the left: a moon at x east is drawn at -x
    c.circle((0, 0), 0.5, color="ink", width=0.8, fill=tint("muted", 0.7))
    pos = {"Io": "below", "Europa": "above", "Ganymede": "above", "Callisto": "above"}
    for n, s in SIGNED.items():
        c.point((-s, TILT[n]), r=1.8)
        c.text((-s, TILT[n]), n, pos=pos[n], gap=4)
    yr = -2.2
    c.segment((x0 + 0.5, yr), (x1 - 0.5, yr), color="ink", width=0.6)
    for t in range(-14, 7, 2):
        c.segment((t, yr), (t, yr + 0.5), color="ink", width=0.5)
    for t in (-14, -10, -5, 0, 5):
        c.text((t, yr), f"{abs(t)}", pos="below", gap=2)
    c.text((x0 + 0.3, 1.6), "east", pos="right", gap=0, color="mutedtext")
    c.text((x1 - 0.3, 1.6), "west", pos="left", gap=0, color="mutedtext")
    c.text((0, yr - 2.0), "diameters of Jupiter", pos="below", gap=1)
    c.view(x0, x1, -6.0, 3.0)
    c.caption = "11 February 2027, 22:00 in Hanoi"


@figure("a1-03-lab-setup", size=(FULL, 2.4), panels=2, share=False, ratios=(1, 1.9), aspect="equal", alt=ALT)
def lab_setup(a, b):
    setup(a)
    sketch(b)

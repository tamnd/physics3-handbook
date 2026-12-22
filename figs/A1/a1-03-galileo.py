"""A1, Chapter 3, fig:kep-galileo. The four large moons of Jupiter on seven nights of January 1610, the first nights
of Galileo's record in Sidereus Nuncius, as JPL Horizons computes them, beside what Galileo wrote.

The places: the extract jupiter-moons-1610.csv of data/A1/horizons-sky (JPL Horizons, the satellite ephemeris
JUP365), at 16:00 UT, near the first hour of the night at Padua, in diameters of Jupiter along the line of the moons,
east on the left as Galileo drew them. A moon within 1.5 diameters of the centre of Jupiter is drawn as an open
circle: it is hard to see in the glare. Galileo's counts, from the translation of Carlos (1880): 7 January two east
and one west; 8 January three west; 10 January two east; 11 January two east; 12 January one east and one west at
the first hour, a third to the east from the third hour; 13 January one east and three west, the first time he saw
four; 15 January four west. 14 January was cloudy.
"""

import csv
import math
import os

import _a1_03 as p3
from phb.figlib import FULL, figure

PATH = os.path.join(p3.HS, "jupiter-moons-1610.csv")
ROWS = [r for r in csv.DictReader(line for line in open(PATH, encoding="utf-8") if not line.startswith("#"))]
DIAM = {r["date_ut"]: float(r["diam_arcsec"]) for r in ROWS if r["body"] == "Jupiter"}
NIGHTS = [7, 8, 10, 11, 12, 13, 15]
LETTER = {"Io": "I", "Europa": "E", "Ganymede": "G", "Callisto": "C"}
SAW = {7: "2 E, 1 W", 8: "3 W", 10: "2 E", 11: "2 E", 12: "1 E, 1 W", 13: "1 E, 3 W", 15: "4 W"}
POS = {}
for r in ROWS:
    if r["body"] in LETTER and r["date_ut"].endswith(" 16:00") and r["date_ut"].startswith("1610-Jan-"):
        d = int(r["date_ut"][9:11])
        if d in NIGHTS:
            x, y = float(r["x_arcsec"]), float(r["y_arcsec"])
            POS.setdefault(d, {})[r["body"]] = math.copysign(math.hypot(x, y), x) / DIAM[r["date_ut"]]
# the numbers of the text: 7 January, Io and Europa 0.3 diameter apart, east; Ganymede west; 13 January, Europa
# alone east and three west; 15 January all four west; 8 January Callisto 10 arc minutes east
assert abs(POS[7]["Io"] - POS[7]["Europa"]) < 0.3 and POS[7]["Ganymede"] < 0 < POS[7]["Callisto"]
assert POS[13]["Europa"] > 0 and all(POS[13][n] < 0 for n in ("Io", "Ganymede", "Callisto"))
assert all(v < 0 for v in POS[15].values())
assert abs(POS[8]["Callisto"] * DIAM["1610-Jan-08 16:00"] / 60 - 10.0) < 0.1

ALT = ("Seven rows, one for each night of January 1610: the 7th, 8th, 10th, 11th, 12th, 13th and 15th. Each row "
       "has the disk of Jupiter in the middle and the four large moons as dots on a line, east on the left, from "
       "JPL Horizons, with the letters I, E, G and C for Io, Europa, Ganymede and Callisto. Moons close to Jupiter "
       "are open circles. On the right of each row is what Galileo wrote: on the 7th two stars east and one west; "
       "on the 8th three west; on the 10th and 11th two east; on the 12th one east and one west; on the 13th one "
       "east and three west; on the 15th four west.")

X0, X1 = -18.0, 17.5
DX = 1.0                           # the step of a row


def row(c, y, d):
    c.segment((-14.5, y), (12.0, y), color="muted", width=0.3, dash="dotted")
    c.point((0, y), r=4.0, color="muted")
    c.text((X0, y), f"{d} Jan", pos="right", gap=0)
    groups = []                                   # moons less than 0.6 diameter apart share one label
    for name, s in sorted(POS[d].items(), key=lambda kv: -kv[1]):
        x = -s
        c.point((x, y), r=1.8, hollow=abs(s) < 1.5)
        if groups and x - groups[-1][-1][0] < 0.6:
            groups[-1].append((x, name))
        else:
            groups.append([(x, name)])
    for g in groups:
        xm = sum(x for x, _ in g) / len(g)
        c.text((xm, y), ", ".join(LETTER[n] for _, n in g), pos="above", gap=3)
    c.text((X1, y), SAW[d], pos="left", gap=0)


@figure("a1-03-galileo", size=(FULL, 3.0), aspect="auto", alt=ALT)
def galileo(c):
    n = len(NIGHTS)
    for i, d in enumerate(NIGHTS):
        row(c, -i * DX, d)
    top = 0.75
    c.text((-10.0, top), "east", pos="above", gap=0, color="mutedtext")
    c.text((8.0, top), "west", pos="above", gap=0, color="mutedtext")
    c.text((X1, top), "Galileo", pos="above left", gap=0)
    yb = -(n - 1) * DX - 0.85
    c.segment((-14, yb), (12, yb), color="ink", width=0.5)
    for t in range(-10, 11, 5):
        c.segment((t, yb), (t, yb + 0.12), color="ink", width=0.5)
        c.text((t, yb), f"{abs(t)}", pos="below", gap=2)
    c.text((0, yb - 0.45), "diameters of Jupiter", pos="below", gap=2)
    c.view(X0 - 0.2, X1 + 0.2, yb - 1.1, top + 0.45)

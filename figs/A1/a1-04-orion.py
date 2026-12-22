"""A1, Chapter 4, fig:tel-orion. The bright stars of Orion as seen from the Earth, east on the left, with their V
magnitudes from the Bright Star Catalogue (data/A1/star-magnitudes; Hoffleit and Warren 1991).

The map is a plain projection about RA 84 degrees, dec 0: x = -(RA - 84) cos(dec), y = dec, in degrees, which is
close enough over 22 degrees near the equator. The area of each dot grows with the brightness of the star (star_r of
_a1_01). All the stars of the catalogue down to V = 4.5 in the box are drawn; nine are named. Alnitak B, 2.4 arcsec
from Alnitak, is part of the dot of Alnitak.
"""

import math

from phb.figlib import figure, style

import _a1_04 as t

RA0 = 84.0
BOX = (72.0, 94.0, -11.0, 11.5)           # RA and dec, degrees
S = [s for s in t.stars() if BOX[0] < s["ra_deg"] < BOX[1] and BOX[2] < s["dec_deg"] < BOX[3]
     and s["name"] != "Alnitak B"]
BY = {s["name"]: s for s in S if s["name"]}
# the place of the name, and the place and the gap in points of the magnitude
NAMES = {"Betelgeuse": ("left", "below left", 1.5), "Rigel": ("right", "below right", 1.5),
         "Bellatrix": ("right", "below right", 1.5), "Saiph": ("left", "below left", 1.5),
         "Meissa": ("above", "right", 2.0), "Mintaka": ("right", "above right", 1.5),
         "Alnilam": ("above left", "above left", 10.5), "Alnitak": ("left", "below left", 1.5),
         "Hatysa": ("right", "below right", 1.5)}
LINES = [("Meissa", "Betelgeuse"), ("Meissa", "Bellatrix"), ("Betelgeuse", "Alnitak"), ("Bellatrix", "Mintaka"),
         ("Mintaka", "Alnilam"), ("Alnilam", "Alnitak"), ("Alnitak", "Saiph"), ("Mintaka", "Rigel"),
         ("Betelgeuse", "Bellatrix")]
assert all(n in BY for n in NAMES) and max(s["vmag"] for s in S) <= 4.5
assert BY["Rigel"]["vmag"] == 0.12 and BY["Betelgeuse"]["vmag"] == 0.50 and BY["Meissa"]["vmag"] == 3.54
assert min(S, key=lambda s: s["vmag"])["name"] == "Rigel"


def xy(s):
    return (-(s["ra_deg"] - RA0) * math.cos(math.radians(s["dec_deg"])), s["dec_deg"])


ALT = ("A map of the stars of Orion with east on the left. Each star is a dot whose size grows with its brightness, "
       "and nine are named with their V magnitudes: Betelgeuse 0.50 at the upper left, Bellatrix 1.64 at the upper "
       "right, Meissa 3.54 at the top, the three stars of the belt, Alnitak 2.05, Alnilam 1.70 and Mintaka 2.23, "
       "across the middle, Hatysa 2.77 below them, Saiph 2.06 at the lower left and Rigel 0.12 at the lower right. "
       "Grey lines join the main stars. A key below gives the dots of magnitude 0 to 4.")


@figure("a1-04-orion", size=(3.6, 3.6), alt=ALT)
def orion(c):
    for a, b in LINES:
        c.segment(xy(BY[a]), xy(BY[b]), color="muted", width=style.CONSTR)
    for s in S:
        t.star(c, xy(s), s["vmag"])
    for n, (pos, mpos, gap) in NAMES.items():
        s = BY[n]
        v = s["vmag"]
        c.text(xy(s), n, pos=pos, gap=t.star_r(v) + 2.0, halo=True)
        c.label(xy(s), f"{v:.2f}", pos=mpos, gap=t.star_r(v) + gap, size="footnotesize", halo=True)
    # the key
    y = BOX[2] - 2.0
    for i, m in enumerate(range(5)):
        p = (-8.0 + 3.2 * i, y)
        t.star(c, p, m)
        c.label(p, f"{m}", pos="right", gap=3, size="footnotesize")
    c.text((-8.0 - 1.0, y), "V", pos="left")
    c.text((-(BOX[0] - RA0) - 0.5, BOX[3]), "west", pos="left", color="mutedtext")
    c.text((-(BOX[1] - RA0) + 0.5, BOX[3]), "east", pos="right", color="mutedtext")

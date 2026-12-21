"""A1, Chapter 1, fig:sky-map-south. The sky of Hanoi facing south at 20:00 (UTC+7) on 1 January 2027: the altitude up
and the azimuth along the bottom from east (left) through south to west (right), both in degrees at one scale. The
area of each dot grows with the brightness of the star; the dashed line is the celestial equator, which meets the
horizon at the east and west points and crosses the meridian at 90 - 21.03 = 68.97 degrees.

The stars are the bright stars of the Bright Star Catalogue (data/A1/bright-stars), placed with the helper _a1_01 (the
model of sims/A1/skychart); Saturn comes from sims/A1/skychart/out/sky.csv. The program checks the stars against it.
"""

import numpy as np

from phb.figlib import FULL, figure

import _a1_01 as k

LAT, LON = k.PLACES["Hanoi"]
T = k.jd(2027, 1, 1, 20)
U = 10.0            # degrees of the sky in one unit of the drawing

SKY = {r["name"]: r for r in k.sky()}
STARS = []          # (name, alt, az, mag) of the stars above the horizon in the south half of the sky
for s in k.stars():
    alt, az = k.star_altaz(s, T, LAT, LON)
    name = s["name"] or s["bayer"]
    if name in SKY:
        assert abs(alt - SKY[name]["alt_deg"]) < 0.02 and abs((az - SKY[name]["az_deg"] + 180) % 360 - 180) < 0.05
    if alt > 0 and 90 <= az <= 270:
        STARS.append((name, alt, az, s["vmag"]))
PLACE = {n: (alt, az) for n, alt, az, _ in STARS}
SATURN = (SKY["Saturn"]["alt_deg"], SKY["Saturn"]["az_deg"])

# the numbers of the caption
EQ_TOP = k.altaz(0.0, 0.0, LAT)[0]
assert abs(EQ_TOP - 69) < 0.1
assert 101.25 < PLACE["Alnilam"][1] < 123.75                                         # Orion east-south-east
assert PLACE["Sirius"][0] < PLACE["Rigel"][0]                                       # Sirius below it
assert PLACE["Aldebaran"][0] > 60 and PLACE["Aldebaran"][1] < 100                   # Aldebaran high in the east
assert 202.5 < SATURN[1] < 247.5                                                    # Saturn south-west
assert 0 < PLACE["Canopus"][0] < 5 and 146.25 < PLACE["Canopus"][1] < 168.75        # Canopus low, south-south-east

NAMES = {"Sirius": "above left", "Canopus": "above", "Rigel": "right", "Betelgeuse": "left",
         "Aldebaran": "right", "Achernar": "above", "Fomalhaut": "above", "Procyon": "right"}

ALT = ("A map of the sky of Hanoi facing south at 20:00 on 1 January 2027, with the altitude up from 0 to 90 degrees "
       "and the azimuth along the bottom from east on the left through south to west on the right. The dots are the "
       "bright stars, larger for brighter stars. The dashed celestial equator rises from the east point, crosses the "
       "meridian at 69 degrees and comes down to the west point. Orion, with Betelgeuse and Rigel about 43 degrees "
       "up, is in the east-south-east, with Sirius below it at 20 degrees; Aldebaran is 64 degrees up in the east; "
       "Saturn is 52 degrees up in the south-west; Canopus is 2.5 degrees up in the south-south-east.")


def P(alt, az):
    x, y = k.south_map(alt, az)
    return (x / U, y / U)


@figure("a1-01-map-south", size=(FULL, 3.15), alt=ALT)
def map_south(c):
    W, H = 9.0, 9.0
    for a in (30, 60, 90):
        c.path([(-W, a / U), (W, a / U)], color="light", width=0.4)
    for az in (90, 135, 225, 270):
        c.path([P(0, az), P(90, az)], color="light", width=0.4)
    c.path([(0, 0), (0, H)], color="muted", width=0.4)
    c.text((0, H), "meridian", pos="above", gap=2, color="muted")
    ha = np.linspace(-90, 90, 181)
    eq = [P(*k.altaz(h, 0.0, LAT)) for h in ha]
    k.equator(c, eq)
    c.text(P(*k.altaz(20, 0.0, LAT)), "celestial equator", pos="above right", gap=2, halo=True)
    c.label((0, EQ_TOP / U), "69^\\circ", pos="above right", gap=2, halo=True)
    k.horizon(c, -W, W, depth=0.25, gap=0.22)
    for name, alt, az, mag in STARS:
        k.star(c, P(alt, az), mag)
    for name, pos in NAMES.items():
        alt, az = PLACE[name]
        c.text(P(alt, az), name, pos=pos, gap=k.star_r(-1.0 if name == "Sirius" else 1.0) + 1.5, halo=True)
    c.point(P(*SATURN), color="ink", hollow=True, r=2.6)
    c.text(P(*SATURN), "Saturn", pos="right", gap=4, halo=True)
    belt = np.mean([P(*PLACE[n]) for n in ("Alnitak", "Alnilam")], axis=0)
    c.text(belt + (0.0, -1.05), "Orion", color="muted", halo=True)
    for az, word in ((90, "E"), (135, "SE"), (180, "S"), (225, "SW"), (270, "W")):
        c.text(P(0, az) + np.array([0, -0.12]), word, pos="below", gap=2)
    for a in (0, 30, 60, 90):
        c.label((-W, a / U), f"{a}^\\circ", pos="left", gap=3, tick=True)

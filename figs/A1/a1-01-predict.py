"""A1, Chapter 1, fig:sky-predict. The sky of Hanoi at 20:00 (UTC+7) on 1 January 2027 as a band of the horizon all
the way round, north at both ends, east, south and west between: the azimuth along the band and the altitude up, both
in degrees at one scale. Star 1 is Kochab, star 2 Betelgeuse, star 3 Canopus; the cross is the north celestial pole.

The places are computed with the helper _a1_01 (the model of sims/A1/skychart) for the bright stars of the Bright Star
Catalogue (data/A1/bright-stars). The program checks them against sims/A1/skychart/out/sky.csv.
"""

from phb.figlib import WIDE, figure

import _a1_01 as k

LAT, LON = k.PLACES["Hanoi"]
T = k.jd(2027, 1, 1, 20)
U = 10.0            # degrees of the sky in one unit of the drawing

SKY = {r["name"]: r for r in k.sky() if r["kind"] == "star"}
UP = []             # (name, alt, az, mag) of the stars above the horizon
for s in k.stars():
    alt, az = k.star_altaz(s, T, LAT, LON)
    name = s["name"] or s["bayer"].replace(" ", "")
    if name in SKY:
        assert abs(alt - SKY[name]["alt_deg"]) < 0.02 and abs((az - SKY[name]["az_deg"] + 180) % 360 - 180) < 0.05
    if alt > 0:
        UP.append((name, alt, az, s["vmag"]))
PLACE = {n: (alt, az) for n, alt, az, _ in UP}
MARKED = [("Kochab", "1"), ("Betelgeuse", "2"), ("Canopus", "3")]

# the numbers of the text: Kochab low in the north and 16 degrees from the pole, Betelgeuse high in the east, Canopus
# low in the south, the pole 21 degrees up
assert abs(PLACE["Kochab"][0] - 5.1) < 0.1 and abs((PLACE["Kochab"][1] + 180) % 360 - 180) < 1
assert abs(90 - k.star_place(k.star_by_name("Kochab"), T)[1] - 16.0) < 0.1
assert PLACE["Betelgeuse"][0] > 40 and abs(PLACE["Betelgeuse"][1] - 90) < 10
assert 0 < PLACE["Canopus"][0] < 5 and abs(PLACE["Canopus"][1] - 180) < 30
assert abs(LAT - 21.03) < 0.01

ALT = ("A band of the horizon of Hanoi all the way round at 20:00 on 1 January 2027, with north at both ends and east, "
       "south and west between, and the altitude up to 90 degrees at the top. The bright stars above the horizon are "
       "dots. Star 1, Kochab, is 5 degrees up in the north, below the north celestial pole, a cross 21 degrees up. "
       "Star 2, Betelgeuse, is 42 degrees up in the east. Star 3, Canopus, is 2.5 degrees up in the south-south-east.")


def P(alt, az):
    return (az / U, alt / U)


def cross(c, p, s=0.28, color="ink"):
    """The mark of a pole: a cross of half size s (units of the drawing)."""
    x, y = p
    c.segment((x - s, y), (x + s, y), color=color, width=0.8)
    c.segment((x, y - s), (x, y + s), color=color, width=0.8)


@figure("a1-01-predict", size=(WIDE, 1.75), alt=ALT)
def predict(c):
    W, H = 360 / U, 90 / U
    c.path([(0, H), (W, H)], color="light", width=0.4)
    for a in (30, 60):
        c.path([(0, a / U), (W, a / U)], color="light", width=0.4)
    for x in (0, W):
        c.path([(x, 0), (x, H)], color="light", width=0.4)
    k.horizon(c, 0, W, depth=0.5, gap=0.45)
    for name, alt, az, mag in UP:
        k.star(c, P(alt, az), mag)
    for name, num in MARKED:
        alt, az = PLACE[name]
        p = P(alt, az)
        c.circle(p, 0.6, color="accent", width=0.8)
        pos = "left" if name == "Kochab" else "right"
        c.label(p, num, pos=pos, color="accent", gap=9, halo=True)
    pole = k.PLACES["Hanoi"][0]
    cross(c, (0, pole / U), s=0.45)
    cross(c, (W, pole / U), s=0.45)
    for az, word in ((0, "N"), (90, "E"), (180, "S"), (270, "W"), (360, "N")):
        c.text((az / U, -0.15), word, pos="below", gap=2)
    for a in (0, 30, 60, 90):
        c.label((0, a / U), f"{a}^\\circ", pos="left", gap=3, tick=True)

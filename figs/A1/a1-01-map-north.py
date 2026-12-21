"""A1, Chapter 1, fig:sky-map-north. The sky of Hanoi facing north at 20:00 (UTC+7) on 1 January 2027: the altitude up
and the azimuth along the bottom from west (left) through north to east (right), both in degrees at one scale. The
cross is the north celestial pole, at the altitude 21.03 degrees, the latitude of Hanoi; Polaris is 0.62 degrees above
it.

The stars are the bright stars of the Bright Star Catalogue (data/A1/bright-stars), placed with the helper _a1_01 (the
model of sims/A1/skychart); the program checks them against sims/A1/skychart/out/sky.csv, and finds the time at which
Deneb sets (21:27) by bisection.
"""

from phb.figlib import WIDE, figure

import _a1_01 as k

LAT, LON = k.PLACES["Hanoi"]
T = k.jd(2027, 1, 1, 20)
U = 10.0            # degrees of the sky in one unit of the drawing

SKY = {r["name"]: r for r in k.sky()}
STARS = []          # (name, alt, az, mag) of the stars above the horizon in the north half of the sky
for s in k.stars():
    alt, az = k.star_altaz(s, T, LAT, LON)
    name = s["name"] or s["bayer"]
    if name in SKY:
        assert abs(alt - SKY[name]["alt_deg"]) < 0.02 and abs((az - SKY[name]["az_deg"] + 180) % 360 - 180) < 0.05
    if alt > 0 and (az <= 90 or az >= 270):
        STARS.append((name, alt, az, s["vmag"]))
PLACE = {n: (alt, az) for n, alt, az, _ in STARS}


def sets(name: str, h0: float, h1: float) -> float:
    """The clock time (hours, UTC+7) at which the star crosses the horizon going down, between h0 and h1."""
    s = k.star_by_name(name)

    def alt(h):
        return k.star_altaz(s, k.jd(2027, 1, 1, 0) + h / 24, LAT, LON)[0]
    for _ in range(60):
        m = (h0 + h1) / 2
        h0, h1 = (m, h1) if alt(m) > 0 else (h0, m)
    return h0


# the numbers of the caption
assert abs(LAT - 21.03) < 0.01 and abs(PLACE["Polaris"][0] - LAT - 0.62) < 0.01
assert PLACE["Capella"][0] > 45 and 22.5 < PLACE["Capella"][1] < 67.5            # Capella high in the north-east
assert PLACE["Mirfak"][0] > 55 and 0 < PLACE["Mirfak"][1] < 45                   # Mirfak high, east of north
assert PLACE["Deneb"][0] < 20 and 292.5 < PLACE["Deneb"][1] < 337.5             # Deneb low in the north-west
assert abs(sets("Deneb", 20, 23) - 21.5) < 0.1                                   # sets at 21:27
assert PLACE["Dubhe"][0] < 5 and 11.25 < PLACE["Dubhe"][1] < 33.75               # Dubhe low, north-north-east
assert k.star_altaz(k.star_by_name("Dubhe"), T + 1 / 24, LAT, LON)[0] > PLACE["Dubhe"][0]   # and climbing

NAMES = {"Polaris": "above left", "Kochab": "left", "Dubhe": "right", "Capella": "right", "Mirfak": "right",
         "Deneb": "above"}

ALT = ("A map of the sky of Hanoi facing north at 20:00 on 1 January 2027, with the altitude up from 0 to 90 degrees "
       "and the azimuth along the bottom from west on the left through north to east on the right. A cross marks the "
       "north celestial pole 21 degrees above the north point, with Polaris 0.6 degrees above it and Kochab 5 "
       "degrees up below it. Capella, 50 degrees up, is high in the north-east and Mirfak, 60 degrees up, in the "
       "north-north-east; Deneb is 14 degrees up in the north-west; Dubhe is 4 degrees up in the north-north-east.")


def P(alt, az):
    x, y = k.north_map(alt, az)
    return (x / U, y / U)


def cross(c, p, s=0.28, color="ink"):
    """The mark of a pole: a cross of half size s (units of the drawing)."""
    x, y = p
    c.segment((x - s, y), (x + s, y), color=color, width=1.0)
    c.segment((x, y - s), (x, y + s), color=color, width=1.0)


@figure("a1-01-map-north", size=(WIDE, 2.65), alt=ALT)
def map_north(c):
    W, H = 9.0, 9.0
    for a in (30, 60, 90):
        c.path([(-W, a / U), (W, a / U)], color="light", width=0.4)
    for az in (270, 315, 45, 90):
        c.path([P(0, az), P(90, az)], color="light", width=0.4)
    c.path([(0, 0), (0, H)], color="muted", width=0.4)
    c.path([(-W, LAT / U), (-0.45, LAT / U)], color="muted", width=0.4, dash="dotted")
    k.horizon(c, -W, W, depth=0.25, gap=0.22)
    for name, alt, az, mag in STARS:
        k.star(c, P(alt, az), mag)
    cross(c, (0, LAT / U), s=0.4, color="accent")
    for name, pos in NAMES.items():
        alt, az = PLACE[name]
        c.text(P(alt, az), name, pos=pos, gap=k.star_r(1.0) + 1.5, halo=True)
    for az, word in ((270, "W"), (315, "NW"), (0, "N"), (45, "NE"), (90, "E")):
        x, y = P(0, az)
        c.text((x, y - 0.12), word, pos="below", gap=2)
    for a in (0, 30, 60, 90):
        c.label((-W, a / U), f"{a}^\\circ", pos="left", gap=3, tick=True)
    c.label((-W, LAT / U), "21^\\circ", pos="left", gap=3, tick=True)

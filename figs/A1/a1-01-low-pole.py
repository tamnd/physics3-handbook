"""A1, Chapter 1, fig:sky-low-pole. The north horizon at 20:00 (UTC+7) on 1 January 2027 from Ca Mau, Ho Chi Minh
City, Hanoi and Ha Giang: altitude up and azimuth across, from north-west to north-east, both in degrees at one scale.
Polaris stands about 0.6 degrees above the latitude of each place; Cassiopeia is high in the north-north-west; the
pointers of the Big Dipper (Dubhe and Merak) are above the horizon only at Hanoi and Ha Giang.

The stars are the bright stars of the Bright Star Catalogue (data/A1/bright-stars) and, for the shapes of Cassiopeia
and the Big Dipper, nine fainter stars of the same catalogue that the extract leaves out (EXTRA, J2000 places from the
Bright Star Catalogue, 5th edition, proper motion left out: under 0.01 degree since 2000). All are placed with the
helper _a1_01 (the model of sims/A1/skychart).
"""

from phb.figlib import FULL, figure

import _a1_01 as k

T = k.jd(2027, 1, 1, 20)
U = 10.0                    # degrees of the sky in one unit of the drawing
W, H = 4.5, 6.2             # the half width (45 degrees of azimuth) and the height (62 degrees) of a panel, in units
PLACES = [("Ca Mau", "Cà Mau"), ("Ho Chi Minh City", "Ho Chi Minh City"), ("Hanoi", "Hanoi"),
          ("Ha Giang", "Hà Giang")]


def hms(h, m, s):
    return 15 * (h + m / 60 + s / 3600)


def dms(d, m, s):
    return d + m / 60 + s / 3600


# HR number, name, RA, Dec (J2000), V: the stars of Cassiopeia and of the Big Dipper missing from the extract
EXTRA = [(21, "Caph", hms(0, 9, 10.69), dms(59, 8, 59.2), 2.27),
         (168, "Schedar", hms(0, 40, 30.44), dms(56, 32, 14.4), 2.23),
         (264, "Gam Cas", hms(0, 56, 42.53), dms(60, 43, 0.3), 2.47),
         (403, "Ruchbah", hms(1, 25, 48.95), dms(60, 14, 7.0), 2.68),
         (542, "Segin", hms(1, 54, 23.73), dms(63, 40, 12.4), 3.38),
         (4295, "Merak", hms(11, 1, 50.48), dms(56, 22, 56.7), 2.37),
         (4554, "Phecda", hms(11, 53, 49.85), dms(53, 41, 41.1), 2.44),
         (4660, "Megrez", hms(12, 15, 25.56), dms(57, 1, 57.4), 3.31),
         (5054, "Mizar", hms(13, 23, 55.5), dms(54, 55, 31.0), 2.27)]
STARS = [dict(s, label=s["name"] or s["bayer"]) for s in k.stars()]
assert not {n for _, n, *_ in EXTRA} & {s["label"] for s in STARS}
STARS += [{"hr": hr, "label": n, "ra_deg": ra, "dec_deg": dec, "pmra_cosdec": 0.0, "pmdec": 0.0, "vmag": v}
          for hr, n, ra, dec, v in EXTRA]
BY = {s["label"]: s for s in STARS}
CAS = ["Caph", "Schedar", "Gam Cas", "Ruchbah", "Segin"]
DIPPER = [("Dubhe", "Merak"), ("Merak", "Phecda"), ("Phecda", "Megrez"), ("Megrez", "Dubhe"), ("Megrez", "Alioth"),
          ("Alioth", "Mizar"), ("Mizar", "Alkaid")]


def sky(place):
    lat, lon = k.PLACES[place]
    return {n: k.star_altaz(s, T, lat, lon) for n, s in BY.items()}


SKY = {p: sky(p) for p, _ in PLACES}

# the numbers of the caption
POLARIS = {"Ca Mau": 9.8, "Ho Chi Minh City": 11.4, "Hanoi": 21.6, "Ha Giang": 23.4}
for p, _ in PLACES:
    lat = k.PLACES[p][0]
    alt = SKY[p]["Polaris"][0]
    assert 0.6 < alt - lat < 0.65 and abs(alt - POLARIS[p]) < 0.06               # about 0.6 above the latitude
    cas = [SKY[p][n] for n in CAS]
    assert all(a > 30 for a, _ in cas) and 326.25 < sum(z for _, z in cas) / 5 < 348.75   # high, north-north-west
    up = {n for a, b in DIPPER for n in (a, b) if SKY[p][n][0] > 0}
    assert up == ({"Dubhe", "Merak"} if p in ("Hanoi", "Ha Giang") else set())       # only the pointers, in the
    assert all(11.25 < SKY[p][n][1] < 33.75 for n in up)                               # north-north-east
assert abs(k.PLACES["Ca Mau"][0] - 9.2) < 0.05 and abs(k.PLACES["Ho Chi Minh City"][0] - 10.8) < 0.05
assert abs(k.PLACES["Hanoi"][0] - 21.0) < 0.05 and abs(k.PLACES["Ha Giang"][0] - 22.8) < 0.05

ALT = ("Four maps of the north horizon at 20:00 on 1 January 2027, from Ca Mau, Ho Chi Minh City, Hanoi and Ha Giang, "
       "with the altitude up and the azimuth across from north-west to north-east. Polaris stands above the north "
       "point at 9.8, 11.4, 21.6 and 23.4 degrees, about 0.6 degrees above the latitude of each place. The W of "
       "Cassiopeia is 30 to 50 degrees up in the north-north-west at all four. Dubhe and Merak, the pointers of the "
       "Big Dipper, stand a few degrees above the horizon in the north-north-east at Hanoi and Ha Giang; further "
       "south they and the rest of the Dipper are below the horizon.")


def P(alt, az):
    x, y = k.north_map(alt, az)
    return x / U, y / U


def inside(alt, az):
    x, y = P(alt, az)
    return alt > 0 and abs(x) <= W - 0.1 and y <= H - 0.1


def panel(c, place):
    s = SKY[place]
    for chain in (list(zip(CAS[:-1], CAS[1:])), DIPPER):
        for a, b in chain:
            if s[a][0] > 0 and s[b][0] > 0:
                c.path([P(*s[a]), P(*s[b])], color="muted", width=0.5)
    k.horizon(c, -W, W, depth=0.18, gap=0.18)
    for n, st in BY.items():
        if inside(*s[n]):
            k.star(c, P(*s[n]), st["vmag"])
    alt = s["Polaris"][0]
    c.text(P(*s["Polaris"]), f"Polaris, {POLARIS[place]}°", pos="left", gap=k.star_r(2.0) + 1.5, halo=True)
    pts = [P(*s[n]) for n in CAS]
    c.text((sum(x for x, _ in pts) / 5, min(y for _, y in pts)), "Cassiopeia", pos="below", gap=k.star_r(2.2) + 2,
           halo=True)
    if s["Dubhe"][0] > 0:
        c.text(P(*s["Dubhe"]), "Big Dipper", pos="above", gap=k.star_r(1.8) + 1.5, halo=True)
    for az, word in ((315, "NW"), (0, "N"), (45, "NE")):
        x, _ = P(0, az)
        c.text((x, -0.12), word, pos="below", gap=2)
    for a in (0, 30, 60):
        c.label((-W, a / U), f"{a}^\\circ", pos="left", gap=3, tick=True)
    assert alt > 0


@figure("a1-01-low-pole", size=(FULL, 3.5), panels=4, cols=2, alt=ALT)
def low_pole(*cs):
    for c, (place, word) in zip(cs, PLACES):
        panel(c, place)
        c.caption = f"{word}, {k.PLACES[place][0]:.1f}° N"

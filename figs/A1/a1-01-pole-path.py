"""A1, Chapter 1, fig:sky-pole-path. The path of the north celestial pole among the stars over one turn of the
precession.

A simple circle model: the pole goes round the pole of the ecliptic at a fixed distance, the tilt 23.44 degrees, at a
uniform rate, one turn in 25 772 years (50.288 arcseconds a year), westward. In the year t its ecliptic longitude is
90 - 360 (t - 2000) / 25772 degrees in the ecliptic frame of J2000. The model leaves out the slow change of the tilt and
of the plane of the orbit, which move the circle by about a degree over ten thousand years.

The map is centred on the pole of the ecliptic (cross), in the azimuthal equidistant projection, as seen from inside
the sky with the pole of today at the top. The stars are those of the Bright Star Catalogue extract
(data/A1/bright-stars) and some more of the same catalogue (EXTRA), all at their J2000 places with the proper motion
left out. The dates are marked every 2000 years; the years before the common era are counted as historians count them
(there is no year 0), so 2000 BCE is the astronomical year -1999.
"""

import math

import numpy as np

from phb.figlib import FULL, figure

import _a1_01 as k

U = 10.0                       # degrees in one unit of the drawing
EPS = 23.44                    # the radius of the circle: the tilt
EPS0 = 23.4393                 # the tilt of J2000, for the ecliptic frame of the stars
PERIOD = 25772.0               # years in one turn
BOX = (-43.0, 43.0, -29.0, 29.0)   # the part of the sky drawn, in degrees about the pole of the ecliptic
MAG = 4.0                      # the faintest star drawn


def hms(h, m, s):
    return 15 * (h + m / 60 + s / 3600)


def dms(d, m, s):
    return d + m / 60 + s / 3600


# HR number, name, RA, Dec (J2000), V: stars of Draco, Ursa Minor, Cepheus, Cygnus, Cassiopeia and the Big Dipper
# that the extract leaves out
EXTRA = [(5291, "Thuban", hms(14, 4, 23.3), dms(64, 22, 33), 3.65),
         (6705, "Eltanin", hms(17, 56, 36.4), dms(51, 29, 20), 2.23),
         (6536, "Rastaban", hms(17, 30, 26.0), dms(52, 18, 5), 2.79),
         (7310, "Del Dra", hms(19, 12, 33.3), dms(67, 39, 42), 3.07),
         (6396, "Zet Dra", hms(17, 8, 47.2), dms(65, 42, 53), 3.17),
         (6132, "Eta Dra", hms(16, 23, 59.5), dms(61, 30, 51), 2.73),
         (5744, "Iot Dra", hms(15, 24, 55.8), dms(58, 57, 58), 3.29),
         (6927, "Chi Dra", hms(18, 21, 3.4), dms(72, 43, 58), 3.57),
         (6688, "Xi Dra", hms(17, 53, 31.7), dms(56, 52, 22), 3.75),
         (4434, "Lam Dra", hms(11, 31, 24.2), dms(69, 19, 52), 3.84),
         (4787, "Kap Dra", hms(12, 33, 29.0), dms(69, 47, 18), 3.87),
         (7582, "Eps Dra", hms(19, 48, 10.4), dms(70, 16, 4), 3.83),
         (5735, "Pherkad", hms(15, 20, 43.7), dms(71, 50, 2), 3.05),
         (6322, "Eps UMi", hms(16, 45, 58.2), dms(82, 2, 14), 4.21),
         (6789, "Yildun", hms(17, 32, 12.9), dms(86, 35, 11), 4.36),
         (5903, "Zet UMi", hms(15, 44, 3.5), dms(77, 47, 40), 4.32),
         (8162, "Alderamin", hms(21, 18, 34.8), dms(62, 35, 8), 2.45),
         (8238, "Alfirk", hms(21, 28, 39.6), dms(70, 33, 39), 3.23),
         (8974, "Errai", hms(23, 39, 20.8), dms(77, 37, 57), 3.21),
         (8465, "Zet Cep", hms(22, 10, 51.3), dms(58, 12, 5), 3.35),
         (8694, "Iot Cep", hms(22, 49, 40.8), dms(66, 12, 2), 3.52),
         (7528, "Del Cyg", hms(19, 44, 58.5), dms(45, 7, 51), 2.87),
         (7796, "Sadr", hms(20, 22, 13.7), dms(40, 15, 24), 2.20),
         (21, "Caph", hms(0, 9, 10.69), dms(59, 8, 59.2), 2.27),
         (168, "Schedar", hms(0, 40, 30.44), dms(56, 32, 14.4), 2.23),
         (264, "Gam Cas", hms(0, 56, 42.53), dms(60, 43, 0.3), 2.47),
         (403, "Ruchbah", hms(1, 25, 48.95), dms(60, 14, 7.0), 2.68),
         (542, "Segin", hms(1, 54, 23.73), dms(63, 40, 12.4), 3.38),
         (4295, "Merak", hms(11, 1, 50.48), dms(56, 22, 56.7), 2.37),
         (4554, "Phecda", hms(11, 53, 49.85), dms(53, 41, 41.1), 2.44),
         (4660, "Megrez", hms(12, 15, 25.56), dms(57, 1, 57.4), 3.31),
         (5054, "Mizar", hms(13, 23, 55.5), dms(54, 55, 31), 2.27)]
STARS = [dict(s, label=s["name"] or s["bayer"]) for s in k.stars()]
STARS += [{"hr": hr, "label": n, "ra_deg": ra, "dec_deg": dec, "vmag": v} for hr, n, ra, dec, v in EXTRA]
BY = {s["label"]: s for s in STARS}


def ecl(ra, dec):
    """The unit vector of a J2000 place in the ecliptic frame of J2000."""
    a, d, e = math.radians(ra), math.radians(dec), math.radians(EPS0)
    x, y, z = math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d)
    return np.array([x, y * math.cos(e) + z * math.sin(e), -y * math.sin(e) + z * math.cos(e)])


def pole(t):
    """The north celestial pole in the year t (astronomical count), in the circle model."""
    lam = math.radians(90 - 360 * (t - 2000) / PERIOD)
    b = math.radians(90 - EPS)
    return np.array([math.cos(b) * math.cos(lam), math.cos(b) * math.sin(lam), math.sin(b)])


def where(v):
    """The place on the map in units: the pole of the ecliptic at the centre, ecliptic longitude 90 degrees up and
    the longitude growing clockwise, as the right ascension does about the celestial pole seen from inside."""
    r = 90 - math.degrees(math.asin(max(-1.0, min(1.0, v[2]))))
    lam = math.atan2(v[1], v[0]) - math.pi / 2
    return r * math.sin(lam) / U, r * math.cos(lam) / U


def ang(a, b):
    return math.degrees(math.acos(max(-1.0, min(1.0, float(a @ b)))))


def nearest(name, t0, t1, step):
    """The year when the pole is nearest to a star, and the distance, searched every step years."""
    v = ecl(BY[name]["ra_deg"], BY[name]["dec_deg"])
    ts = np.arange(t0, t1 + step / 2, step)
    d = [ang(pole(t), v) for t in ts]
    i = int(np.argmin(d))
    return float(ts[i]), d[i]


# the numbers of the caption and the text, each with the step halved: only the digits that stay are kept
assert abs(ang(pole(2000), ecl(0.0, 90.0))) < 0.01                  # the model starts at the pole of J2000
assert abs(360 * 3600 / PERIOD - 50.288) < 0.001                    # 50.288 arcseconds a year
for step in (2.0, 1.0):
    ty, dy = nearest("Thuban", -4000, -1500, step)
    assert round(ty, -2) == -2800 and dy < 0.5                       # Thuban: under half a degree about 2800 BCE
    tp, dp = nearest("Polaris", 1900, 2300, step)
    assert round(tp, -2) == 2100 and round(dp, 1) == 0.5             # Polaris: nearest about 2100
    tv, dv = nearest("Vega", 12000, 16000, step)
    assert round(tv, -3) == 14000 and 4 < dv < 6                     # Vega: about 5 degrees, about 14 000
assert ang(pole(2000 + PERIOD), pole(2000)) < 1e-9                  # one turn closes the circle

# the dates marked: the years 10 000 BCE to 14 000 every 2000 years
MARKS = [(1 - y, f"{y // 1000} 000 BCE" if y >= 10000 else f"{y} BCE") for y in range(10000, 0, -2000)]
MARKS += [(1, "1 CE")] + [(y, f"{y // 1000} 000" if y >= 10000 else f"{y}") for y in range(2000, 14001, 2000)]

ALT = ("A map of the northern sky centred on the pole of the ecliptic, marked by a cross. The north celestial pole "
       "draws a circle of radius 23.44 degrees about it in 25 772 years, marked every 2000 years from 10 000 BCE to "
       "14 000. The pole is near Polaris at the top today and passes 0.5 degrees from it about 2100. It moves left and "
       "down past Cepheus and Cygnus, and passes about 5 degrees from Vega at the bottom about 14 000. Going back in "
       "time from the top, it passes within half a degree of Thuban in Draco, to the right, about 2800 BCE.")

# the names of the stars: the position of the words
NAMES = {"Polaris": "above left", "Kochab": "left", "Thuban": "above right", "Vega": "below right",
         "Deneb": "left", "Eltanin": "below", "Alderamin": "right", "Dubhe": "left", "Schedar": "below"}

SIDE = {2000: "above right", 4000: "below right"}   # Polaris left of the mark of 2000, a star above that of 4000


def inside(p, m=0.0):
    return BOX[0] / U + m <= p[0] <= BOX[1] / U - m and BOX[2] / U + m <= p[1] <= BOX[3] / U - m


@figure("a1-01-pole-path", size=(FULL, 3.6), alt=ALT)
def pole_path(c):
    c.path([where(pole(t)) for t in np.linspace(2000, 2000 + PERIOD, 721)], color="accent", width=0.9)
    for s in STARS:
        if s["vmag"] > MAG and s["label"] != "Thuban":
            continue
        p = where(ecl(s["ra_deg"], s["dec_deg"]))
        if inside(p):
            k.star(c, p, s["vmag"])
    for t, lab in MARKS:
        x, y = where(pole(t))
        c.point((x, y), color="accent", r=1.6)
        pos = SIDE.get(t, round(math.degrees(math.atan2(y, x))))     # outward, or clear of a star
        c.text((x, y), lab, pos=pos, gap=4.5, halo=True)
    for n, pos in NAMES.items():
        s = BY[n]
        c.text(where(ecl(s["ra_deg"], s["dec_deg"])), n, pos=pos, gap=k.star_r(s["vmag"]) + 1.8, halo=True)
    for p, q in (((-0.15, 0), (0.15, 0)), ((0, -0.15), (0, 0.15))):
        c.segment(p, q, color="ink", width=1.0)

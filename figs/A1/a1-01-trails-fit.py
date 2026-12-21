"""A1, Chapter 1, fig:sky-trails-fit. Star trails from 20:00 to 22:00 (UTC+7) on 1 January 2027 in a frame of 50 by 40
degrees: (a) north of Hanoi, (b) south of Sydney at the same moment (00:00 to 02:00 on 2 January, Sydney summer time,
UTC+11; at 20:00 there the Sun has not set). Three points (20:00, 21:00, 22:00) on each of three trails give three
circles, and their centres fall on the celestial pole.

The frame is a map centred on the pole of the date, in the azimuthal equidistant projection: the distance from the
pole is true to scale and each trail is an exact circle about the pole, as in a photo taken with the camera aimed at
the pole. The horizon is then a curve. The stars are the stars of the Bright Star Catalogue to magnitude 4.5 in the
extract (data/A1/bright-stars) and eight stars of the same catalogue that the extract leaves out (EXTRA: J2000 places,
proper motion left out), placed with the helper _a1_01 (the model of sims/A1/skychart) every two minutes.
"""

import math

import numpy as np

from phb.figlib import FULL, figure

import _a1_01 as k

U = 10.0                    # degrees in one unit of the drawing
HOURS = (20.0, 21.0, 22.0)  # the three points of a trail
N = 61                      # the places along a trail, every two minutes


def hms(h, m, s):
    return 15 * (h + m / 60 + s / 3600)


def dms(d, m, s):
    return d + m / 60 + s / 3600


# HR number, name, RA, Dec (J2000), V: stars near the north pole missing from the extract
EXTRA = [(5735, "Pherkad", hms(15, 20, 43.7), dms(71, 50, 2), 3.05),
         (8974, "Errai", hms(23, 39, 20.8), dms(77, 37, 57), 3.21),
         (8162, "Alderamin", hms(21, 18, 34.8), dms(62, 35, 8), 2.45),
         (5291, "Thuban", hms(14, 4, 23.3), dms(64, 22, 33), 3.65),
         (21, "Caph", hms(0, 9, 10.69), dms(59, 8, 59.2), 2.27),
         (168, "Schedar", hms(0, 40, 30.44), dms(56, 32, 14.4), 2.23),
         (6322, "Eps UMi", hms(16, 45, 58.2), dms(82, 2, 14), 4.21),
         (6789, "Yildun", hms(17, 32, 12.9), dms(86, 35, 11), 4.36)]
STARS = [dict(s, label=s["name"] or s["bayer"]) for s in k.stars()]
STARS += [{"hr": hr, "label": n, "ra_deg": ra, "dec_deg": dec, "pmra_cosdec": 0.0, "pmdec": 0.0, "vmag": v}
          for hr, n, ra, dec, v in EXTRA]
BY = {s["label"]: s for s in STARS}

# place, the frame (x0, x1, y0, y1) in degrees about the pole, the three stars of the fit, the labels
PANELS = [("Hanoi", (-28.0, 22.0, -23.0, 17.0), ["Kochab", "Errai", "Alderamin"]),
          ("Sydney", (-42.5, 7.5, -23.0, 17.0), ["Acrux", "Atria", "Alpha Centauri"])]


def where(s, t, place):
    """The place of a star on the map of the pole, in degrees: looking at the north pole, west (the way the stars go
    above it) is on the left; looking at the south pole, west is on the right. Up is toward the zenith."""
    lat, lon = k.PLACES[place]
    ra, dec = k.star_place(s, t)
    h = math.radians(k.lst(t, lon) - ra)
    if lat > 0:
        p = 90 - dec
        return -p * math.sin(h), p * math.cos(h)
    p = 90 + dec
    return p * math.sin(h), p * math.cos(h)


def horizon_pts(place):
    """The horizon on the map of the pole: the points of altitude 0 for the azimuths about the pole's side."""
    lat, _ = k.PLACES[place]
    phi = math.radians(lat)
    out = []
    for a in np.linspace(-80, 80, 321):
        A = math.radians(a if lat > 0 else 180 + a)
        dec = math.degrees(math.asin(math.cos(phi) * math.cos(A)))
        h = math.atan2(-math.sin(A), -math.sin(phi) * math.cos(A))
        if lat > 0:
            p = 90 - dec
            out.append((-p * math.sin(h), p * math.cos(h)))
        else:
            p = 90 + dec
            out.append((p * math.sin(h), p * math.cos(h)))
    return out


def clock(place, hour):
    return k.jd(2027, 1, 1, hour)        # the same moment at both places: the clock of Hanoi, UTC+7


def trail(s, place):
    lat, lon = k.PLACES[place]
    out = []
    for i in range(N):
        t = clock(place, HOURS[0] + (HOURS[-1] - HOURS[0]) * i / (N - 1))
        out.append((where(s, t, place), k.star_altaz(s, t, lat, lon)[0]))
    return out


def circle3(p, q, r):
    """The centre and the radius of the circle through three points."""
    (x1, y1), (x2, y2), (x3, y3) = p, q, r
    a = np.array([[x2 - x1, y2 - y1], [x3 - x1, y3 - y1]])
    b = 0.5 * np.array([x2 ** 2 - x1 ** 2 + y2 ** 2 - y1 ** 2, x3 ** 2 - x1 ** 2 + y3 ** 2 - y1 ** 2])
    c = np.linalg.solve(a, b)
    return c, float(np.hypot(*(np.array(p) - c)))


FITS = {}
for place, _, names in PANELS:
    FITS[place] = []
    for n in names:
        pts = [where(BY[n], clock(place, h), place) for h in HOURS]
        centre, r = circle3(*pts)
        assert np.hypot(*centre) < 1e-3                 # the centre is the pole (to 0.001 degree)
        FITS[place].append((n, pts, r))

# the numbers of the caption and of the text
LAT_H, LAT_S = k.PLACES["Hanoi"][0], k.PLACES["Sydney"][0]
assert abs(LAT_H - 21.03) < 0.005 and abs(-LAT_S - 33.87) < 0.005   # the centre stands at the latitude
pol = np.hypot(*where(BY["Polaris"], clock("Hanoi", 20), "Hanoi"))
assert abs(pol - 0.62) < 0.005                                    # Polaris 0.62 degrees from the pole
t20 = clock("Hanoi", 20)
assert abs(k.star_altaz(BY["Polaris"], t20, *k.PLACES["Hanoi"])[0] - LAT_H - 0.62) < 0.01   # and above it at 20:00
v1, v2 = (k.vec(*k.star_altaz(BY[n], t20, *k.PLACES["Hanoi"])) for n in ("Polaris", "Kochab"))
assert abs(math.degrees(math.acos(v1 @ v2)) - 16.6) < 0.05      # Polaris to Kochab, 16.6 degrees
for n in ("Acrux", "Mimosa", "Gacrux", "Del Cru", "Alpha Centauri", "Hadar"):
    assert all(where(BY[n], clock("Sydney", h), "Sydney")[0] < -20 for h in HOURS)   # left of the pole


def inside(p, box, m=0.0):
    x0, x1, y0, y1 = box
    return x0 + m <= p[0] <= x1 - m and y0 + m <= p[1] <= y1 - m


def runs(pts, keep):
    """The runs of consecutive points that pass keep."""
    out, cur = [], []
    for p in pts:
        if keep(p):
            cur.append(p)
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return [r for r in out if len(r) > 1]


def u(p):
    return p[0] / U, p[1] / U


# the names: the position of the words and the hour of the point of the trail they go by
NAMES = {"Hanoi": {"Polaris": ("above right", 22), "Kochab": ("below right", 22), "Errai": ("right", 22),
                   "Alderamin": ("right", 22)},
         "Sydney": {"Atria": ("above right", 22)}}

ALT = ("Two frames of star trails from 20:00 to 22:00 on 1 January 2027, each 50 by 40 degrees. In the frame north of "
       "Hanoi the trails are short arcs about a cross, the north celestial pole, 21.03 degrees above the curved "
       "horizon at the bottom; Polaris draws a tiny arc 0.62 degrees above the cross. Three open circles on each of "
       "the trails of Kochab, Errai and Alderamin fix three dashed circles, all centred on the cross. In the frame "
       "south of Sydney the cross, the south celestial pole, is 33.87 degrees up; Crux and the pointers are to its "
       "left, and the three circles through the points on the trails of Acrux, Alpha Centauri and Atria are again "
       "centred on the cross.")


def panel(c, place, box):
    x0, x1, y0, y1 = box
    lat = k.PLACES[place][0]
    for n, pts, r in FITS[place]:
        circ = [(r * math.cos(a), r * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 721)]
        for run in runs(circ, lambda p: inside(p, box)):
            c.path([u(p) for p in run], color="accent", width=0.5, dash="dashed")
    for s in STARS:
        if s["vmag"] > 4.5:
            continue
        tr = trail(s, place)
        for run in runs([p if a > 0 else None for p, a in tr], lambda p: p is not None and inside(p, box)):
            c.path([u(p) for p in run], color="ink", width=round(0.3 + 0.25 * k.star_r(s["vmag"]), 2))
    if lat > 0:
        hz = horizon_pts(place)
        for run in runs(hz, lambda p: inside(p, box)):
            c.path([u(p) for p in run], color="ink", width=k.HORIZON)
            for i in range(0, len(run), 4):
                x, y = u(run[i])
                if inside(run[i], box, m=1.0):
                    c.path([(x, y), (x - 0.12, y - 0.17)], color="muted", width=0.4)
        c.path([(0, -lat / U), (0, -0.25)], color="ink", width=0.5, arrow="<->")
        c.label((0, -lat / U / 2), f"{lat:.2f}^\\circ", pos="right", gap=3, halo=True)
    else:
        c.label((0, 0), f"{-lat:.2f}^\\circ", pos="below left", gap=4, halo=True)
    for n, pts, r in FITS[place]:
        for p in pts:
            c.point(u(p), color="accent", hollow=True, r=2.2)
    for p, q in (((-0.18, 0), (0.18, 0)), ((0, -0.18), (0, 0.18))):
        c.segment(p, q, color="ink", width=1.0)
    for n, (pos, hour) in NAMES[place].items():
        p = where(BY[n], clock(place, hour), place)
        c.text(u(p), n, pos=pos, gap=3, halo=True)
    c.path([(x0 / U, y0 / U), (x1 / U, y0 / U), (x1 / U, y1 / U), (x0 / U, y1 / U), (x0 / U, y0 / U)],
           color="ink", width=0.6)


@figure("a1-01-trails-fit", size=(FULL, 2.6), panels=2, alt=ALT)
def trails_fit(a, b):
    for c, (place, box, _) in zip((a, b), PANELS):
        panel(c, place, box)
    a.caption = "north of Hanoi"
    b.caption = "south of Sydney"
    b.text(u((-42.0, 15.5)), "Crux", pos="right", gap=0, halo=True)       # above the trails of Crux
    b.text(u((-42.0, -21.0)), "pointers", pos="right", gap=0, halo=True)   # left of the trails of the pointers

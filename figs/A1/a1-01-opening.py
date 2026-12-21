"""A1, Chapter 1, fig:sky-opening. The sky to the north of Hanoi on the night of 1 January 2027, from 20:00 to 23:00
(UTC+7), as a camera on a tripod records it in a stack of photos: each star draws a trail.

The frame is a map centred on the north celestial pole of the date, in the azimuthal equidistant projection, with the
zenith up: the distance from the pole is true to scale, so each trail is an exact arc of a circle about the pole, as in
a photo taken with the camera aimed at the pole. The horizon is then a curve, 21 degrees below the pole. The stars are
those of the Bright Star Catalogue extract (data/A1/bright-stars) to magnitude 4.0 and some more of the same catalogue
that the extract leaves out (EXTRA: J2000 places, proper motion left out), placed with the helper _a1_01 (the model of
sims/A1/skychart) every two minutes. The width of a trail grows with the brightness of the star.
"""

import math

import numpy as np

from phb.figlib import FULL, figure

import _a1_01 as k

U = 10.0                    # degrees in one unit of the drawing
LAT, LON = k.PLACES["Hanoi"]
H0, H1 = 20.0, 23.0         # the clock of the night, UTC+7
N = 91                      # the places along a trail, every two minutes
MAG = 4.0                   # the faintest star drawn
BOX = (-50.0, 50.0, -27.0, 40.0)   # the frame (x0, x1, y0, y1) in degrees about the pole


def hms(h, m, s):
    return 15 * (h + m / 60 + s / 3600)


def dms(d, m, s):
    return d + m / 60 + s / 3600


# HR number, name, RA, Dec (J2000), V: stars of the northern sky that the extract leaves out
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
         (936, "Algol", hms(3, 8, 10.13), dms(40, 57, 20.3), 2.12),
         (4295, "Merak", hms(11, 1, 50.48), dms(56, 22, 56.7), 2.37),
         (4554, "Phecda", hms(11, 53, 49.85), dms(53, 41, 41.1), 2.44),
         (4660, "Megrez", hms(12, 15, 25.56), dms(57, 1, 57.4), 3.31),
         (5054, "Mizar", hms(13, 23, 55.5), dms(54, 55, 31), 2.27)]
STARS = [dict(s, label=s["name"] or s["bayer"]) for s in k.stars()]
assert not {n for _, n, *_ in EXTRA} & {s["label"] for s in STARS}
STARS += [{"hr": hr, "label": n, "ra_deg": ra, "dec_deg": dec, "pmra_cosdec": 0.0, "pmdec": 0.0, "vmag": v}
          for hr, n, ra, dec, v in EXTRA]
BY = {s["label"]: s for s in STARS}


def clock(h):
    return k.jd(2027, 1, 1, h)


def where(s, t):
    """The place of a star on the map of the pole, in degrees: west (the way the stars go above the pole) on the left,
    the zenith up."""
    ra, dec = k.star_place(s, t)
    h = math.radians(k.lst(t, LON) - ra)
    p = 90 - dec
    return -p * math.sin(h), p * math.cos(h)


def horizon_at(a):
    """The point of the horizon at azimuth a (degrees east of north) on the map of the pole."""
    phi, A = math.radians(LAT), math.radians(a)
    dec = math.degrees(math.asin(math.cos(phi) * math.cos(A)))
    h = math.atan2(-math.sin(A), -math.sin(phi) * math.cos(A))
    p = 90 - dec
    return -p * math.sin(h), p * math.cos(h)


def inside(p, m=0.0):
    x0, x1, y0, y1 = BOX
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


def circle3(p, q, r):
    """The centre of the circle through three points."""
    (x1, y1), (x2, y2), (x3, y3) = p, q, r
    a = np.array([[x2 - x1, y2 - y1], [x3 - x1, y3 - y1]])
    b = 0.5 * np.array([x2 ** 2 - x1 ** 2 + y2 ** 2 - y1 ** 2, x3 ** 2 - x1 ** 2 + y3 ** 2 - y1 ** 2])
    return np.linalg.solve(a, b)


TIMES = [clock(H0 + (H1 - H0) * i / (N - 1)) for i in range(N)]
TRAILS = {s["label"]: [(where(s, t), k.star_altaz(s, t, LAT, LON)[0]) for t in TIMES]
          for s in STARS if s["vmag"] <= MAG}

# the numbers of the caption
POLE_ALT = LAT                                      # the pole stands at the latitude above the horizon
assert round(POLE_ALT) == 21
for n in ("Dubhe", "Schedar", "Capella", "Kochab", "Deneb"):
    tr = TRAILS[n]
    assert np.hypot(*circle3(tr[0][0], tr[N // 2][0], tr[-1][0])) < 1e-3   # one centre for all: the pole
pv = [k.vec(*k.star_altaz(BY["Polaris"], t, LAT, LON)) for t in (TIMES[0], TIMES[-1])]
pol_move = math.degrees(math.acos(pv[0] @ pv[1]))
assert pol_move < 0.5                               # Polaris hardly moves: under half a degree in three hours
assert all(inside(p) for p, a in TRAILS["Polaris"])
for n in ("Schedar", "Dubhe"):
    assert 0 < TRAILS[n][-1][0][1] < 10                 # at 23:00 a little above the pole
assert TRAILS["Schedar"][-1][0][0] < -25 < 25 < TRAILS["Dubhe"][-1][0][0]

# the names, near the trail and clear of every line (see place)
NAMES = ["Kochab", "Dubhe", "Schedar"]

PT = (BOX[1] - BOX[0]) / (FULL * 72)          # degrees in one point of the page: the width of the frame binds


def lines():
    """Points along every line drawn: the trails in sight, the horizon and the arrow of the pole."""
    pts = [p for tr in TRAILS.values() for p, a in tr if a > 0 and inside(p)]
    pts += [horizon_at(a) for a in np.linspace(-90, 90, 721)]
    pts += [(0.0, y) for y in np.linspace(-LAT, 0, 85)]
    return np.array(pts)


def place(name, line_pts, taken):
    """A centre for the name of a star near its trail, the nearer the end in sight the better, with the box of the
    words (9 pt, as estimated) clear of every line, of the frame and of the names placed before."""
    w, h, gap = (4.6 * len(name) + 3) * PT, 11 * PT, 3 * PT
    trail = [p for p, a in TRAILS[name] if a > 0 and inside(p)]
    for q in trail[::-3]:
        for th in range(0, 360, 30):
            cx = q[0] + math.cos(math.radians(th)) * (w / 2 + gap)
            cy = q[1] + math.sin(math.radians(th)) * (h / 2 + gap)
            box = (cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2)
            if not (inside((box[0], box[2]), m=1.0) and inside((box[1], box[3]), m=1.0)):
                continue
            m = 1.5 * PT
            hit = ((line_pts[:, 0] > box[0] - m) & (line_pts[:, 0] < box[1] + m)
                   & (line_pts[:, 1] > box[2] - m) & (line_pts[:, 1] < box[3] + m))
            if hit.any() or any(b[0] < box[1] and box[0] < b[1] and b[2] < box[3] and box[2] < b[3] for b in taken):
                continue
            taken.append(box)
            return cx, cy
    raise ValueError(f"no room for the name of {name}")


ALT = ("Star trails in the sky to the north of Hanoi from 20:00 to 23:00 on 1 January 2027. Each bright star draws an "
       "arc of a circle, 45 degrees, an eighth of a turn, in three hours. All the arcs are centred "
       "on one point, the north celestial pole, 21 degrees above the curved horizon at the bottom. Polaris, near the "
       "centre, draws a tiny arc of under half a degree. At 23:00 Schedar in Cassiopeia is on the left and "
       "Dubhe in the Big Dipper on the right, both a little above the pole.")


@figure("a1-01-opening", size=(FULL, 3.4), alt=ALT)
def opening(c):
    x0, x1, y0, y1 = BOX
    for s in STARS:
        if s["label"] not in TRAILS:
            continue
        w = round(0.3 + 0.25 * k.star_r(s["vmag"]), 2)
        for run in runs([p if a > 0 else None for p, a in TRAILS[s["label"]]],
                        lambda p: p is not None and inside(p)):
            c.path([u(p) for p in run], color="ink", width=w)
    hz = [horizon_at(a) for a in np.linspace(-90, 90, 361)]
    for run in runs(hz, inside):
        c.path([u(p) for p in run], color="ink", width=k.HORIZON)
        for i in range(0, len(run), 3):
            x, y = u(run[i])
            if inside(run[i], m=1.0):
                c.path([(x, y), (x - 0.12, y - 0.17)], color="muted", width=0.4)
    for a, lab in ((-45, "NW"), (0, "N"), (45, "NE")):
        c.text(u(horizon_at(a)), lab, pos="below", gap=6, halo=True)
    c.path([(0, -LAT / U), (0, -0.25)], color="ink", width=0.5, arrow="<->")
    c.label((0, -LAT / U / 2), f"{round(POLE_ALT)}^\\circ", pos="right", gap=3, halo=True)
    for p, q in (((-0.035, 0), (0.035, 0)), ((0, -0.035), (0, 0.035))):   # the pole, inside the arc of Polaris
        c.segment(p, q, color="accent", width=0.6)
    c.text(u(TRAILS["Polaris"][-1][0]), "Polaris", pos="above right", gap=4, halo=True)
    pts, taken = lines(), []
    for n in NAMES:
        c.text(u(place(n, pts, taken)), n, pos="center", halo=True)
    c.path([(x0 / U, y0 / U), (x1 / U, y0 / U), (x1 / U, y1 / U), (x0 / U, y1 / U), (x0 / U, y0 / U)],
           color="ink", width=0.6)

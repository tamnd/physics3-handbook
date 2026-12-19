"""M1, Chapter 13: the data, the models and the shared drawings of the figures of Accelerated frames.

Each figure and the text use the numbers of this file, so that they agree. The asserts check the numbers that the
text prints.
"""

import csv
import math
import os
import random

from phb.figlib import style, tint

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "M1")

G = 9.81                 # m/s^2, the constant g of constants.yaml, the value of g in the worked examples
GM_E = 3.986004e14       # m^3/s^2, nominal terrestrial mass parameter (IAU 2015 B3)
R_E = 6.3781e6           # m, nominal equatorial radius of the Earth (IAU 2015 B3)
GM_SUN = 1.3271244e20    # m^3/s^2, nominal solar mass parameter (IAU 2015 B3)
AU = 149597870700.0      # m
MOON_RATIO = 1.23000371e-2   # mass of the Moon over the mass of the Earth (IAU, pitjeva2009)
GM_MOON = MOON_RATIO * GM_E
D_MOON = 3.844e8         # m, semi-major axis of the orbit of the Moon (williams2024)
T_SIDEREAL = 86164.1     # s, the sidereal day
OMEGA_E = 2 * math.pi / T_SIDEREAL
assert abs(OMEGA_E - 7.292e-5) < 0.0005e-5

# ---------------------------------------------------------------------------------------------- the braking bus
# A bus brakes at A = 3.0 m/s^2. A strap (a pendulum of length 0.30 m and mass 0.20 kg) hangs from the roof.
BUS_A, BUS_L, BUS_M = 3.0, 0.30, 0.20
BUS_THETA = math.degrees(math.atan(BUS_A / G))
BUS_T = BUS_M * math.hypot(G, BUS_A)
assert abs(BUS_THETA - 17.00) < 0.005 and abs(BUS_T - 2.052) < 0.0005
assert abs(math.hypot(G, BUS_A) / G - 1.046) < 0.001


def smooth_step(t, t0, w):
    """0 before t0, 1 after t0 + w, a smooth cosine ramp in between."""
    if t <= t0:
        return 0.0
    if t >= t0 + w:
        return 1.0
    return 0.5 - 0.5 * math.cos(math.pi * (t - t0) / w)


BUS_T_ON, BUS_T_OFF, BUS_RAMP = 0.5, 3.5, 0.3
BUS_GAMMA = 0.6          # 1/s, the damping rate of the strap (air and the pivot)


def bus_a(t):
    """The braking (the size of the backward acceleration of the bus) at time t, in m/s^2."""
    return BUS_A * (smooth_step(t, BUS_T_ON, BUS_RAMP) - smooth_step(t, BUS_T_OFF, BUS_RAMP))


def bus_swing(t1=6.0, dt=0.001):
    """The angle (rad, forward positive) of the strap against time, from the equation of motion in the bus frame:
    L theta'' = -g sin theta + A cos theta - gamma L theta'. RK4 from rest. Returns (ts, thetas)."""
    def f(t, y):
        th, w = y
        return (w, (-G * math.sin(th) + bus_a(t) * math.cos(th)) / BUS_L - BUS_GAMMA * w)
    ts, ys = [0.0], [(0.0, 0.0)]
    t, y = 0.0, (0.0, 0.0)
    while t < t1 - 1e-12:
        k1 = f(t, y)
        k2 = f(t + dt / 2, (y[0] + dt / 2 * k1[0], y[1] + dt / 2 * k1[1]))
        k3 = f(t + dt / 2, (y[0] + dt / 2 * k2[0], y[1] + dt / 2 * k2[1]))
        k4 = f(t + dt, (y[0] + dt * k3[0], y[1] + dt * k3[1]))
        y = (y[0] + dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]),
             y[1] + dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]))
        t += dt
        ts.append(t)
        ys.append(y)
    return ts, [v[0] for v in ys]


_ts, _th = bus_swing()
BUS_MAX = math.degrees(max(_th))
_win = _th[int(round(2.3 / 0.001)):int(round(3.4 / 0.001))]
BUS_MEAN = math.degrees(sum(_win) / len(_win))
assert abs(BUS_MEAN - BUS_THETA) < 1.0, BUS_MEAN   # in the last period before the stop it swings about the tilt
assert abs(BUS_MAX - 30.5) < 0.1, BUS_MAX   # the first swing goes far past the tilt
BUS_PERIOD = 2 * math.pi * math.sqrt(BUS_L / G)
assert abs(BUS_PERIOD - 1.099) < 0.001

# ---------------------------------------------------------------------------------------------- the lift
# A person of 70 kg on a bathroom scale in a lift. The scale reads F_N; a scale in kilograms shows F_N / g.
LIFT_M = 70.0
LIFT_AUP = 1.5
LIFT_FN = LIFT_M * (G + LIFT_AUP)
assert abs(LIFT_FN - 791.7) < 0.05 and abs(LIFT_FN / G - 80.7) < 0.05
LIFT_FN_DOWN = LIFT_M * (G - LIFT_AUP)
assert abs(LIFT_FN_DOWN - 581.7) < 0.05 and abs(LIFT_FN_DOWN / G - 59.3) < 0.05

# A lift ride up: speed up at 1.2 m/s^2 for 2.0 s, run at 2.4 m/s for 6.0 s, slow down at 1.2 m/s^2 for 2.0 s.
RIDE = [(0.0, 1.0, 0.0), (1.0, 3.0, 1.2), (3.0, 9.0, 0.0), (9.0, 11.0, -1.2), (11.0, 13.0, 0.0)]


def ride_a(t, w=0.25):
    """The acceleration of the lift, with ramps of w seconds at each change."""
    return 1.2 * (smooth_step(t, 1.0 - w / 2, w) - smooth_step(t, 3.0 - w / 2, w)
                  - smooth_step(t, 9.0 - w / 2, w) + smooth_step(t, 11.0 - w / 2, w))


assert abs(1.2 * 2.0 * 6.0 + 1.2 * 2.0 * 2.0 - 19.2) < 1e-9   # the height of the ride: 2.4 + 14.4 + 2.4 m

# ---------------------------------------------------------------------------------------------- the phone drop
# A phone is held still for 0.50 s, let go from 1.00 m, falls freely and lands on a cushion. The cushion is a
# spring and a damper: k/m = 400 1/s^2 and c/m = 12 1/s. The accelerometer reads the push of the hand or of the
# cushion over m, sampled at 200 Hz with a noise of 0.05 m/s^2.
DROP_H, DROP_HOLD = 1.00, 0.50
DROP_K, DROP_C = 400.0, 12.0
DROP_FS, DROP_NOISE = 200, 0.05
DROP_TFALL = math.sqrt(2 * DROP_H / G)
assert abs(DROP_TFALL - 0.4515) < 0.00005


def drop_record(t1=1.6, seed=7):
    """The model record: a list of (t, reading in m/s^2)."""
    rng = random.Random(seed)
    dt = 1e-4
    y, v = DROP_H, 0.0
    t = 0.0
    out = []
    nxt = 0.0
    while t <= t1:
        if t < DROP_HOLD:
            push, acc = G, 0.0
        else:
            comp = -y
            push = DROP_K * comp - DROP_C * v if comp > 0 else 0.0
            push = max(push, 0.0)
            acc = push - G
        if t >= nxt - 1e-12:
            out.append((t, push + rng.gauss(0, DROP_NOISE)))
            nxt += 1.0 / DROP_FS
        if t >= DROP_HOLD:
            v += acc * dt
            y += v * dt
        t += dt
    return out


_rec = drop_record()
_peak = max(r for _, r in _rec)
assert 60 < _peak < 130, _peak

# ---------------------------------------------------------------------------------------------- orbits
H_ISS = 420e3
G_ISS = GM_E / (R_E + H_ISS) ** 2
assert abs(G_ISS - 8.625) < 0.001
H_MICRO = 710e3
G_MICRO = GM_E / (R_E + H_MICRO) ** 2
assert abs(G_MICRO - 7.934) < 0.001 and abs(G_MICRO * 1e-15 - 7.9e-15) < 0.05e-15

# ---------------------------------------------------------------------------------------------- the tower drop
TOWER_H = 100.0
TOWER_T = math.sqrt(2 * TOWER_H / G)
assert abs(TOWER_T - 4.515) < 0.0005


def east_shift(lat_deg, h=TOWER_H):
    """The eastward shift (1/3) Omega g t^3 cos(lat) of a body dropped from rest from the height h."""
    t = math.sqrt(2 * h / G)
    return OMEGA_E * G * t ** 3 * math.cos(math.radians(lat_deg)) / 3


assert abs(east_shift(0) - 0.0219) < 0.0001 and abs(east_shift(45) - 0.0155) < 0.0001

# ---------------------------------------------------------------------------------------------- tides
TID_MOON = 2 * GM_MOON * R_E / D_MOON ** 3
TID_SUN = 2 * GM_SUN * R_E / AU ** 3
assert abs(TID_MOON - 1.101e-6) < 0.001e-6 and abs(TID_SUN - 5.057e-7) < 0.001e-7
assert abs(TID_MOON / TID_SUN - 2.18) < 0.005
assert abs(TID_MOON / G - 1.12e-7) < 0.005e-7
# The equilibrium tide: h(theta) = (H/2)(3 cos^2 theta - 1) with H = (M/M_E) R^4 / d^3; range 3H/2.
H_MOON = MOON_RATIO * R_E ** 4 / D_MOON ** 3
H_SUN = GM_SUN / GM_E * R_E ** 4 / AU ** 3
RANGE_MOON, RANGE_SUN = 1.5 * H_MOON, 1.5 * H_SUN
assert abs(RANGE_MOON - 0.538) < 0.001 and abs(RANGE_SUN - 0.247) < 0.001
assert abs(RANGE_MOON + RANGE_SUN - 0.785) < 0.001 and abs(RANGE_MOON - RANGE_SUN - 0.291) < 0.001
SYNODIC = 29.530589      # d, the mean synodic month
LUNAR_DAY = 1 / (1 / 0.99726957 - 1 / 27.321661)   # d, the time from one transit of the Moon to the next
assert abs(LUNAR_DAY * 24 - 24.84) < 0.01
T_M2, T_S2, T_N2, T_K1, T_O1 = 12.4206012, 12.0, 12.65834751, 23.93447213, 25.81934166   # h
T_SPRING = 1 / (1 / T_S2 - 1 / T_M2) / 24
assert abs(T_SPRING - 14.77) < 0.01 and abs(2 * T_SPRING - SYNODIC) < 0.01


def tidal_acc(p, d=(1.0, 0.0), k=1.0, exact_d=None):
    """The tidal acceleration at the point p (in units of the Earth radius) from a body in the direction d, in the
    linear form k (3 (p.d) d - p). With exact_d (the distance of the body in Earth radii), the exact difference of
    the pull at p and at the centre, times exact_d^3 so that it agrees with the linear form for small p."""
    if exact_d is None:
        s = p[0] * d[0] + p[1] * d[1]
        return (k * (3 * s * d[0] - p[0]), k * (3 * s * d[1] - p[1]))
    D = (exact_d * d[0], exact_d * d[1])
    q = (D[0] - p[0], D[1] - p[1])
    r3 = math.hypot(*q) ** 3
    f = k * exact_d ** 3
    return (f * (q[0] / r3 - D[0] / exact_d ** 3), f * (q[1] / r3 - D[1] / exact_d ** 3))


_a = tidal_acc((1.0, 0.0), exact_d=60.27)
assert abs(_a[0] - 2.0) < 0.06 and abs(tidal_acc((0.0, 1.0))[1] + 1.0) < 1e-12

# The new and the full moons of January 2025 from the mean synodic month, from the new moon of 6 January 2000,
# 18:14 UTC. The true times (US Naval Observatory) are: full moon 13 January 22:27 UTC, new moon 29 January 12:36 UTC.
NEW_2000 = 6 + (18 + 14 / 60) / 24      # day of January 2000


def days_from_2000(y, m, d, h=0.0):
    """Days from 0 January 2000, 00:00 UTC, of the date (y, m, d) and hour h."""
    import datetime
    return (datetime.datetime(y, m, d) - datetime.datetime(2000, 1, 1)).days + 1 + h / 24


def mean_phases(day0, day1):
    """The mean new moons and full moons between two days counted from 0 January 2000: a list of (day, kind)."""
    out = []
    n0 = math.floor((day0 - NEW_2000) / SYNODIC) - 1
    for n in range(n0, n0 + 5):
        for frac, kind in ((0.0, "new"), (0.5, "full")):
            t = NEW_2000 + (n + frac) * SYNODIC
            if day0 <= t <= day1:
                out.append((t, kind))
    return out


# The phases of the Moon in January 2025 (US Naval Observatory, usno2026), in days from 1 January 00:00 UTC.
PHASES_2025 = [(d - 1 + (h + mi / 60) / 24, k) for d, h, mi, k in
               ((6, 23, 56, "first quarter"), (13, 22, 27, "full"), (21, 20, 31, "last quarter"), (29, 12, 36, "new"))]
assert abs(PHASES_2025[1][0] - 12.935) < 0.001 and abs(PHASES_2025[3][0] - 28.525) < 0.001
_jan = days_from_2000(2025, 1, 1)
_ph = mean_phases(_jan, _jan + 31)
assert [k for _, k in _ph] == ["full", "new"]
assert abs(_ph[0][0] - days_from_2000(2025, 1, 13, 22.45)) < 1.0
assert abs(_ph[1][0] - days_from_2000(2025, 1, 29, 12.6)) < 1.0


def boston():
    """The hourly sea level at Boston, January 2025: lists of hours from 1 January 00:00 UTC, heights (m) and
    sigma (m)."""
    path = os.path.join(DATA, "boston-tide-2025", "extract", "hourly.csv")
    hs, zs, ss = [], [], []
    with open(path) as f:
        for i, row in enumerate(csv.DictReader(f)):
            hs.append(float(i))
            zs.append(float(row["height_m"]))
            ss.append(float(row["sigma_m"]))
    return hs, zs, ss


def solve(A, b):
    """Solve the square system A x = b by Gauss elimination with pivots."""
    n = len(b)
    M = [list(A[i]) + [b[i]] for i in range(n)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c:
                f = M[r][c] / M[c][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


def tide_fit():
    """A least-squares fit of the mean and the five main tides (M2, S2, N2, K1, O1) to the Boston record.
    Returns the mean (m) and a dict name -> (amplitude in m, phase in rad, period in h), and the rms residual."""
    hs, zs, _ = boston()
    periods = {"M2": T_M2, "S2": T_S2, "N2": T_N2, "K1": T_K1, "O1": T_O1}
    names = list(periods)

    def row(t):
        r = [1.0]
        for n in names:
            w = 2 * math.pi / periods[n]
            r += [math.cos(w * t), math.sin(w * t)]
        return r

    X = [row(t) for t in hs]
    k = len(X[0])
    A = [[sum(x[i] * x[j] for x in X) for j in range(k)] for i in range(k)]
    b = [sum(x[i] * z for x, z in zip(X, zs)) for i in range(k)]
    c = solve(A, b)
    out = {}
    for i, n in enumerate(names):
        a, s = c[1 + 2 * i], c[2 + 2 * i]
        out[n] = (math.hypot(a, s), math.atan2(s, a), periods[n])
    res = [z - sum(ci * xi for ci, xi in zip(c, x)) for x, z in zip(X, zs)]
    rms = math.sqrt(sum(r * r for r in res) / len(res))
    return c[0], out, rms


def peak(zs, i):
    """The extreme of the parabola through the readings i - 1, i, i + 1 (hourly readings miss the true high or low
    water by up to a few centimetres)."""
    if i == 0 or i == len(zs) - 1:
        return zs[i]
    a, b, c = zs[i - 1], zs[i], zs[i + 1]
    d = a - 2 * b + c
    if d == 0:
        return b
    return b - (a - c) ** 2 / (8 * d)


def daily_ranges():
    """The range (highest minus lowest water) of each tidal day of 24.84 h in the record: a list of
    (centre in days, range in m, sigma in m). The extremes come from parabolas through three hourly readings; the
    sigma is that of a difference of two readings, from the spread of the six-minute readings in each hour."""
    hs, zs, ss = boston()
    n = len(hs)
    w = LUNAR_DAY * 24
    out = []
    t0 = 0.0
    while t0 + w <= n:
        idx = [i for i in range(n) if t0 <= hs[i] < t0 + w]
        zi = [zs[i] for i in idx]
        imax = idx[zi.index(max(zi))]
        imin = idx[zi.index(min(zi))]
        out.append(((t0 + w / 2) / 24, peak(zs, imax) - peak(zs, imin), math.hypot(ss[imax], ss[imin])))
        t0 += w
    return out


# ---------------------------------------------------------------------------------------------- rotating frames
# A merry-go-round of radius 2.0 m turns at 1.0 rad/s, anticlockwise seen from above. A ball leaves the centre at
# 3.0 m/s toward a friend on the rim.
MGR_R, MGR_W, MGR_V = 2.0, 1.0, 3.0
MGR_T = MGR_R / MGR_V
MGR_ANG = math.degrees(MGR_W * MGR_T)
MGR_ARC = MGR_R * MGR_W * MGR_T
assert abs(MGR_T - 0.667) < 0.001 and abs(MGR_ANG - 38.2) < 0.05 and abs(MGR_ARC - 1.33) < 0.005
assert abs(2 * MGR_W * MGR_V - 6.0) < 1e-12


def mgr_ground(t):
    return (MGR_V * t, 0.0)


def mgr_rotating(t):
    """The ball in the frame of the merry-go-round: the ground position turned back by Omega t."""
    x, y = mgr_ground(t)
    a = -MGR_W * t
    return (x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a))


# A lamp post stands at 5.0 m from the axis of a merry-go-round that turns at 0.50 rad/s.
POST_R, POST_W = 5.0, 0.50
POST_V = POST_W * POST_R
POST_CF, POST_COR = POST_W ** 2 * POST_R, 2 * POST_W * POST_V
assert abs(POST_V - 2.5) < 1e-12 and abs(POST_CF - 1.25) < 1e-12 and abs(POST_COR - 2.5) < 1e-12
assert abs((POST_COR - POST_CF) - POST_V ** 2 / POST_R) < 1e-12

# The terms on a puck at r = 0.15 m that moves out at 0.40 m/s on a turntable at 33 1/3 turns a minute.
TT_W = 2 * math.pi * (100 / 3) / 60
TT_R, TT_V = 0.15, 0.40
assert abs(TT_W - 3.491) < 0.001
assert abs(TT_W ** 2 * TT_R - 1.83) < 0.005 and abs(2 * TT_W * TT_V - 2.79) < 0.005

# ---------------------------------------------------------------------------------------------- problems
CURVE_V, CURVE_R = 15.0, 50.0
CURVE_A = CURVE_V ** 2 / CURVE_R
assert abs(CURVE_A - 4.5) < 1e-12 and abs(math.degrees(math.atan(CURVE_A / G)) - 24.64) < 0.005
BH_GM = 10 * GM_SUN
BH_L = 2.0
BH_R1 = 1.0e6
assert abs(2 * BH_GM * BH_L / BH_R1 ** 3 - 5.31e3) < 0.01e3
BH_RG = (2 * BH_GM * BH_L / G) ** (1 / 3)
assert abs(BH_RG / 1e3 - 8150) < 5
BH_RS = 2 * BH_GM / 299792458.0 ** 2
assert abs(BH_RS / 1e3 - 29.5) < 0.1
STATION_R = 100.0
STATION_W = math.sqrt(G / STATION_R)
assert abs(STATION_W - 0.3132) < 0.0001 and abs(2 * math.pi / STATION_W - 20.06) < 0.01
assert abs(STATION_W * 60 / (2 * math.pi) - 2.99) < 0.005

# ---------------------------------------------------------------------------------------------- drawings


def errbar(c, p, q, color="ink", cap=2.0):
    """An error bar from p to q (points of the drawing), with caps of cap points."""
    c.segment(p, q, color=color, width=style.CTRL)
    d = (q[0] - p[0], q[1] - p[1])
    across = (1, 0) if abs(d[1]) >= abs(d[0]) else (0, 1)
    c.tick(p, across, length=cap, color=color)
    c.tick(q, across, length=cap, color=color)


def num(v, nd=3):
    s = f"{v:.{nd}f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


class Frame:
    """A graph box: the data range xr x yr is drawn in the box (x0, y0, x1, y1) of the drawing."""

    def __init__(self, c, xr, yr, box):
        self.c, self.xr, self.yr, self.box = c, xr, yr, box
        self.kx = (box[2] - box[0]) / (xr[1] - xr[0])
        self.ky = (box[3] - box[1]) / (yr[1] - yr[0])

    def __call__(self, x, y):
        return (self.box[0] + (x - self.xr[0]) * self.kx, self.box[1] + (y - self.yr[0]) * self.ky)

    def pts(self, xs, ys):
        return [self(x, y) for x, y in zip(xs, ys)]

    def fn(self, f, x0, x1, n=200):
        return [self(x0 + (x1 - x0) * i / n, f(x0 + (x1 - x0) * i / n)) for i in range(n + 1)]

    def axes(self, xlabel="t\\,(\\mathrm{s})", ylabel="", xticks=(), yticks=(), xticklabels=None,
             yticklabels=None, grid=True, xat=0.0, yat=None, over=0.4, ticksize="footnotesize", xlabelpos="right",
             ylabelpos="right"):
        c = self.c
        yat = self.xr[0] if yat is None else yat
        x0, x1 = self.xr
        y0, y1 = self.yr
        if grid:
            for x in xticks:
                c.path([self(x, y0), self(x, y1)], color="light", width=style.GRID, layer=0)
            for y in yticks:
                c.path([self(x0, y), self(x1, y)], color="light", width=style.GRID, layer=0)
        a, b = self(x0, xat), self(x1, xat)
        c.path([a, (b[0] + over, b[1])], color="ink", width=style.AXIS, arrow="->", layer=0)
        a, b = self(yat, y0), self(yat, y1)
        c.path([a, (b[0], b[1] + over)], color="ink", width=style.AXIS, arrow="->", layer=0)
        if xlabel:
            p = self(x1, xat)
            c.label((p[0] + over, p[1]), xlabel, pos=xlabelpos, gap=2)
        if ylabel:
            p = self(yat, y1)
            c.label((p[0], p[1] + over), ylabel, pos=ylabelpos, gap=3)
        for i, x in enumerate(xticks):
            p = self(x, xat)
            c.tick(p, (0, 1))
            lab = xticklabels[i] if xticklabels else num(x)
            if lab != "":
                c.label(p, lab, pos="below", size=ticksize, gap=2.6)
        for i, y in enumerate(yticks):
            p = self(yat, y)
            c.tick(p, (1, 0))
            lab = yticklabels[i] if yticklabels else num(y)
            if lab != "":
                c.label(p, lab, pos="left", size=ticksize, gap=2.6)

    def errbar(self, x, y, sy=0.0, sx=0.0, color="ink", cap=2.0):
        if sy:
            errbar(self.c, self(x, y - sy), self(x, y + sy), color=color, cap=cap)
        if sx:
            errbar(self.c, self(x - sx, y), self(x + sx, y), color=color, cap=cap)


def ground(c, x0, x1, y=0.0, hatch=0.25):
    """A floor line with short hatch marks under it."""
    c.segment((x0, y), (x1, y), color="ink", width=style.AXIS)
    n = int((x1 - x0) / hatch)
    for i in range(n):
        a = x0 + (i + 0.5) * hatch
        c.segment((a, y), (a - 0.12, y - 0.12), color="muted", width=style.CONSTR)


def person(c, x, y, h=2.0, color="ink", arm=None, lean=0.0):
    """A stick person with the feet at (x, y) and height h; arm is the angle of the arms in degrees."""
    head_r = 0.11 * h
    hip = (x, y + 0.48 * h)
    neck = (x + lean, y + 0.78 * h)
    c.circle((neck[0], neck[1] + head_r + 0.02 * h), head_r, color=color, width=style.VECTOR, fill="white")
    c.segment(hip, neck, color=color, width=style.CURVE)
    c.segment(hip, (x - 0.13 * h, y), color=color, width=style.CURVE)
    c.segment(hip, (x + 0.13 * h, y), color=color, width=style.CURVE)
    sh = (neck[0], neck[1] - 0.05 * h)
    a = math.radians(-70 if arm is None else arm)
    hand = (sh[0] + 0.32 * h * math.cos(a), sh[1] + 0.32 * h * math.sin(a))
    c.segment(sh, hand, color=color, width=style.CURVE)
    return hand


def ball(c, p, r, color="accent", k=0.6, label=None):
    c.circle(p, r, color=color, width=style.VECTOR, fill=tint(color, k))
    if label:
        c.label(p, label, pos="center")


def bus(c, x0, y0, w=4.0, h=1.9, color="muted"):
    """A bus seen from the side, facing right: the body from (x0, y0) with width w and height h, two wheels and
    windows. Returns the point of the roof above the middle."""
    r = 0.28
    c.rounded_rect(x0, y0 + r, x0 + w, y0 + r + h, 0.18, color=color, width=style.VECTOR, fill=tint(color, 0.9))
    for k in range(4):
        wx = x0 + 0.25 + k * (w - 0.5) / 4
        c.rounded_rect(wx, y0 + r + 0.95, wx + (w - 0.5) / 4 - 0.12, y0 + r + h - 0.25, 0.05, color=color,
                       width=style.CTRL, fill="white")
    for wx in (x0 + 0.7, x0 + w - 0.7):
        c.circle((wx, y0 + r), r, color="ink", width=style.CTRL, fill=tint("ink", 0.55))
    return (x0 + w / 2, y0 + r + h - 0.05)


def box(c, x0, y0, x1, y1, color="ink", fill=None, width=None):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, closed=True, fill=fill,
           width=style.VECTOR if width is None else width)


def rot(p, a):
    """The point p turned by the angle a (rad) about the origin."""
    return (p[0] * math.cos(a) - p[1] * math.sin(a), p[0] * math.sin(a) + p[1] * math.cos(a))


def add(p, q, k=1.0):
    return (p[0] + k * q[0], p[1] + k * q[1])

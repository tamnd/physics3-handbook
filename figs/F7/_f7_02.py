"""F7, Chapter 2: the data and the models that the figures of the chapter share.

data/F7/tycho-mars/extract/tycho-mars.csv holds the twelve oppositions of Mars of Kepler's chapter 15 (Frisch,
Opera omnia III, 1860, p. 241) and the test of his vicarious hypothesis on them in chapter 18 (pp. 253 to 255).
data/F7/sidereus-1610/extract holds Galileo's distances of the moons of Jupiter (Favaro, Opere III.1, 1892, pp. 81
to 94) and the sine fit to the outer moon; data/A1/horizons-sky/extract/jupiter-moons-1610.csv holds Callisto from
JPL Horizons at 16 h UT on each night from 7 January to 2 March 1610.

The circle models of Mars (Section 2): a circle of radius 1 with its centre at the origin, the Sun at the distance
es from the centre on one side and the equant at eq on the other; the planet moves at a uniform angle about the
equant. Kepler's vicarious hypothesis has es = 0.11332, eq = 0.07232 (p. 250); the bisected eccentricity has
es = eq = 0.09282 (p. 258). The ellipse has e = 0.09264 (p. 328) and a = 1. All angles from the aphelion.
"""

from __future__ import annotations

import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data")
TM = os.path.join(DATA, "F7", "tycho-mars", "extract", "tycho-mars.csv")
SID = os.path.join(DATA, "F7", "sidereus-1610", "extract", "sidereus-1610.csv")
FIT = os.path.join(DATA, "F7", "sidereus-1610", "extract", "outer-moon-fit.csv")
HZ = os.path.join(DATA, "A1", "horizons-sky", "extract", "jupiter-moons-1610.csv")


def _read(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith("#")))


# ---------------------------------------------------------------------------------------------- Mars
OPP = _read(TM)
YEARS = [int(r["date_julian"][:4]) for r in OPP]
LON = [float(r["lon_deg"]) for r in OPP]               # observed longitude, chapter 15
MEAN = [float(r["mean_lon_deg"]) for r in OPP]         # mean longitude, chapter 15
RES = [int(r["computed_minus_observed_arcsec"]) / 60 for r in OPP]   # chapter 18, minutes, our sign
APHELION = 148 + 44 / 60                               # chapter 18, the aphelion of 1582, p. 253

VIC = (0.11332, 0.07232)
BIS = (0.09282, 0.09282)
E_ELL = 0.09264


def wrap(a: float) -> float:
    """An angle in radians brought into (-pi, pi]."""
    return (a + math.pi) % (2 * math.pi) - math.pi


def circle(m: float, es: float, eq: float) -> tuple[float, float]:
    """Angle (radians, from the aphelion) and distance of the planet seen from the Sun, for the angle m about the
    equant. The aphelion is on +x: the centre at 0, the equant at +eq, the Sun at -es."""
    ux, uy = math.cos(m), math.sin(m)
    b = eq * ux
    s = -b + math.sqrt(b * b - (eq * eq - 1))
    px, py = eq + s * ux, s * uy
    return math.atan2(py, px + es), math.hypot(px + es, py)


def ellipse(m: float, e: float) -> tuple[float, float]:
    """Angle (radians, from the aphelion) and distance from the Sun on an ellipse with a = 1, for the mean anomaly
    m counted from the aphelion (Kepler's equation)."""
    mp = m + math.pi
    E = mp
    for _ in range(60):
        E -= (E - e * math.sin(E) - mp) / (1 - e * math.cos(E))
    v = 2 * math.atan2(math.sqrt(1 + e) * math.sin(E / 2), math.sqrt(1 - e) * math.cos(E / 2))
    return wrap(v - math.pi), 1 - e * math.cos(E)


def against_ellipse(deg: float, model: tuple[float, float]) -> tuple[float, float]:
    """Longitude (minutes of arc) and distance of a circle model minus the ellipse, at the angle deg (degrees)
    about the equant, which is the mean anomaly from the aphelion."""
    m = math.radians(deg)
    vc, rc = circle(m, *model)
    ve, re = ellipse(m, E_ELL)
    return math.degrees(wrap(vc - ve)) * 60, rc - re


def inequality_fit() -> tuple[float, float, float]:
    """Least squares of true minus mean longitude (degrees) = a sin L + b cos L over the twelve oppositions;
    returns a, b and the scatter about the sine, with n - 2 degrees of freedom."""
    d = [(lo - me + 180) % 360 - 180 for lo, me in zip(LON, MEAN)]
    s = [math.sin(math.radians(x)) for x in MEAN]
    c = [math.cos(math.radians(x)) for x in MEAN]
    ss, cc, sc = sum(v * v for v in s), sum(v * v for v in c), sum(u * v for u, v in zip(s, c))
    sy, cy = sum(u * v for u, v in zip(s, d)), sum(u * v for u, v in zip(c, d))
    det = ss * cc - sc * sc
    a, b = (sy * cc - cy * sc) / det, (cy * ss - sy * sc) / det
    rms = math.sqrt(sum((y - a * u - b * w) ** 2 for y, u, w in zip(d, s, c)) / (len(d) - 2))
    return a, b, rms


DIFF = [(lo - me + 180) % 360 - 180 for lo, me in zip(LON, MEAN)]
INEQ_A, INEQ_B, INEQ_RMS = inequality_fit()
INEQ_AMP = math.hypot(INEQ_A, INEQ_B)
INEQ_PERI = math.degrees(math.atan2(-INEQ_B, INEQ_A)) % 360    # where a sin L + b cos L crosses zero going up

assert len(OPP) == 12 and YEARS[0] == 1580 and YEARS[-1] == 1604
assert round(max(RES), 2) == 2.2 and round(min(RES), 2) == -1.78
assert round(INEQ_AMP, 2) == 10.40 and round(INEQ_PERI) == 329 and round(INEQ_RMS, 2) == 0.43
assert round(DIFF[0], 2) == 10.65 and round(DIFF[4], 2) == -9.92


def _worst(model):
    return max((abs(against_ellipse(k / 2, model)[0]), k / 2) for k in range(720))


assert round(_worst(BIS)[0], 2) == 7.83 and round(_worst(VIC)[0], 2) == 1.17
assert round(max(abs(against_ellipse(k / 2, BIS)[1]) for k in range(720)), 4) == 0.0043
assert round(max(abs(against_ellipse(k / 2, VIC)[1]) for k in range(720)), 4) == 0.0207

# Kepler's test of chapter 18 (pp. 253 to 255) adds 3' 55" to each mean longitude of the table, his correction of
# Tycho's mean longitudes in chapter 16 (p. 249), and takes the aphelion of each year, 148 deg 44' 27" for 1582.
MEAN_FIX = (3 + 55 / 60) / 60
APH_1582 = 148 + 44 / 60 + 27 / 3600


def place_1582(model: tuple[float, float], fix: float = MEAN_FIX) -> float:
    """Longitude (degrees) of the opposition of 1582 in a circle model, from the mean longitude of p. 241."""
    return math.degrees(circle(math.radians(MEAN[1] + fix - APH_1582), *model)[0]) + APH_1582


# minutes past Cancer 0: vicarious 16 deg 57.1' (Kepler 16 deg 57' 4", p. 253); bisected 17 deg 3.2' (Kepler 17 deg
# 4 3/4', p. 258); without the 3' 55" both come out 3.4' smaller
assert round((place_1582(VIC) - 90) * 60, 1) == 1017.1 and round((place_1582(BIS) - 90) * 60, 1) == 1023.2
assert round((place_1582(VIC) - place_1582(VIC, 0)) * 60, 1) == 3.4
assert round((place_1582(BIS) - place_1582(BIS, 0)) * 60, 1) == 3.4

# ---------------------------------------------------------------------------------------------- Jupiter
STARS = _read(SID)
FITROWS = {r["quantity"]: r for r in _read(FIT)}
T_FIT = float(FITROWS["period_day"]["value"])
ST_FIT = float(FITROWS["period_day"]["std_error"])
A_FIT = float(FITROWS["A_arcmin"]["value"])
B_FIT = float(FITROWS["B_arcmin"]["value"])
AMP_FIT = float(FITROWS["amplitude_arcmin"]["value"])
S_FIT = float(FITROWS["residual_sd_arcmin"]["value"])
SCALE = float(FITROWS["scale_galileo_over_horizons"]["value"])
OUTER = [(float(r["t_day"]), float(r["offset_arcmin"]), r["date"]) for r in STARS if r["outer_moon"] == "1"]


def jd(y: int, m: int, d: float) -> float:
    """Julian day of a Gregorian date (Meeus, chapter 7)."""
    if m <= 2:
        y, m = y - 1, m + 12
    a = y // 100
    b = 2 - a + a // 4
    return math.floor(365.25 * (y + 4716)) + math.floor(30.6001 * (m + 1)) + d + b - 1524.5


T_REF = jd(1610, 2, 1)   # the time origin of the fit, 1 February 1610 at 0 h UT


def _callisto() -> list[tuple[float, float]]:
    months = {"Jan": 1, "Feb": 2, "Mar": 3}
    out = []
    for r in _read(HZ):
        if r["body"] == "Callisto":
            _, mo, rest = r["date_ut"].split("-")
            out.append((jd(1610, months[mo], int(rest[:2]) + 16 / 24) - T_REF, float(r["x_arcsec"]) / 60))
    return sorted(out)


CALLISTO = _callisto()


def callisto_at(t: float) -> float:
    """Callisto east of Jupiter in minutes, linear between the nights of Horizons."""
    for (t0, x0), (t1, x1) in zip(CALLISTO, CALLISTO[1:]):
        if t0 <= t <= t1:
            return x0 + (x1 - x0) * (t - t0) / (t1 - t0)
    raise ValueError(t)


def model(t: float) -> float:
    """The fitted sine of eq:nas-elongation, minutes east of Jupiter."""
    w = 2 * math.pi * t / T_FIT
    return A_FIT * math.sin(w) + B_FIT * math.cos(w)


PAIRS = [(abs(callisto_at(t)), abs(x)) for t, x, _ in OUTER]   # (Horizons, Galileo), minutes, without sign

assert len(OUTER) == 27 and len(CALLISTO) == 55
assert round(T_FIT, 3) == 16.613 and round(AMP_FIT, 2) == 11.97 and round(S_FIT, 2) == 1.35
assert round(math.hypot(A_FIT, B_FIT), 2) == 11.97 and round(SCALE, 3) == 1.342
assert all(9.0 <= g <= 14.0 for _, g in PAIRS) and all(g > h for h, g in PAIRS)
assert round(sum(g / h for h, g in PAIRS) / len(PAIRS), 3) == SCALE


# ---------------------------------------------------------------------------------------------- the lab
# The simulated record of lab:nas-moons. Callisto and the other moons from JPL Horizons at 15 h UT, 20 January to 5
# March 2027 (data/A1/horizons-sky/extract/jupiter-moons-2027.csv), distances in diameters of Jupiter, east positive.
# Each reading is the true distance divided by 1.10 (a disk that looks 10 percent too large), plus a random error with
# a standard deviation of 0.3 diameters, rounded to 0.1. A night is cloudy with a chance of 0.3 (Python random, seed
# 2027). Moons within 1 diameter of Jupiter are lost in its glare. These are not measurements.
HZ27 = os.path.join(DATA, "A1", "horizons-sky", "extract", "jupiter-moons-2027.csv")
LAB_HOUR = 15 / 24
LAB_CUT = 8.0            # a point at 8 diameters or more is the outer moon
# (day of February 2027, the farthest point, Callisto named with a sky chart); 0 = 1 February
LAB = [(-11, -3.6, -3.6), (-10, 4.5, 1.2), (-9, -6.9, 5.4), (-8, 9.2, 9.2), (-6, 12.0, 12.0), (-5, 11.2, 11.2),
       (-4, 8.9, 8.9), (-3, 5.1, 5.1), (1, -10.5, -10.5), (2, -12.1, -12.1), (3, -11.1, -11.1), (5, -6.3, -6.2),
       (6, -6.4, -1.4), (7, -2.3, 2.3), (8, 7.2, 7.2), (9, 10.2, 10.2), (10, 11.9, 11.9), (11, 11.7, 11.7),
       (12, 10.7, 10.7), (14, -2.7, 2.6), (15, 4.6, -1.4), (16, 6.9, -5.1), (19, -11.9, -11.9), (20, -10.7, -10.7),
       (27, 11.9, 11.9), (28, 11.1, 11.1), (29, 9.3, 9.3), (31, 6.0, 1.8)]


def fit_sine(ts: list[float], xs: list[float], lo: float = 12.0, hi: float = 22.0, step: float = 0.001) -> dict:
    """x = A sin(2 pi t/T) + B cos(2 pi t/T): a grid in T, linear least squares in A and B, and the standard errors
    of T and of the amplitude from the covariance of all three parameters, as data/F7/sidereus-1610/fetch.py does."""
    def lin(period):
        s = [math.sin(2 * math.pi * t / period) for t in ts]
        c = [math.cos(2 * math.pi * t / period) for t in ts]
        ss, cc, sc = sum(v * v for v in s), sum(v * v for v in c), sum(u * v for u, v in zip(s, c))
        sx, cx = sum(u * v for u, v in zip(s, xs)), sum(u * v for u, v in zip(c, xs))
        det = ss * cc - sc * sc
        a, b = (sx * cc - cx * sc) / det, (cx * ss - sx * sc) / det
        return a, b, sum((x - a * u - b * v) ** 2 for x, u, v in zip(xs, s, c))
    period = min((lin(lo + k * step)[2], lo + k * step) for k in range(int(round((hi - lo) / step)) + 1))[1]
    a, b, rss = lin(period)
    rows = []
    for t in ts:
        w = 2 * math.pi * t / period
        rows.append((math.sin(w), math.cos(w), (a * math.cos(w) - b * math.sin(w)) * (-w / period)))
    m = [[sum(r[i] * r[j] for r in rows) for j in range(3)] for i in range(3)]
    det = (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
           + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
    inv = [[(m[(j + 1) % 3][(i + 1) % 3] * m[(j + 2) % 3][(i + 2) % 3]
             - m[(j + 1) % 3][(i + 2) % 3] * m[(j + 2) % 3][(i + 1) % 3]) / det for j in range(3)] for i in range(3)]
    s2 = rss / (len(ts) - 3)
    r = math.hypot(a, b)
    return {"T": period, "A": a, "B": b, "R": r, "s": math.sqrt(s2), "sT": math.sqrt(s2 * inv[2][2]), "n": len(ts),
            "sR": math.sqrt(s2 * (a * a * inv[0][0] + b * b * inv[1][1] + 2 * a * b * inv[0][1])) / r}


def _horizons_2027() -> tuple[list[tuple[float, float]], dict[int, float]]:
    """Callisto east of Jupiter in diameters at 15 h UT each night, and the diameter of Jupiter each day."""
    months = {"Jan": 1, "Feb": 2, "Mar": 3}
    t0 = jd(2027, 2, 1)
    cal, diam = {}, {}
    rows = _read(HZ27)
    for r in rows:
        _, mo, rest = r["date_ut"].split("-")
        day = int(jd(2027, months[mo], int(rest[:2])) - t0)
        if r["body"] == "Jupiter":
            diam[day] = float(r["diam_arcsec"])
    for r in rows:
        _, mo, rest = r["date_ut"].split("-")
        day = int(jd(2027, months[mo], int(rest[:2])) - t0)
        if r["body"] == "Callisto" and rest[3:8] == "15:00" and day in diam:
            x, y = float(r["x_arcsec"]), float(r["y_arcsec"])
            cal[day] = math.copysign(math.hypot(x, y), x) / diam[day]
    return sorted((d + LAB_HOUR, u) for d, u in cal.items()), diam


CAL27, DIAM27 = _horizons_2027()
LAB_RULE = [(d + LAB_HOUR, u) for d, u, _ in LAB if abs(u) >= LAB_CUT]
LAB_NAMED = [(d + LAB_HOUR, u) for d, _, u in LAB]
FIT_RULE = fit_sine([t for t, _ in LAB_RULE], [u for _, u in LAB_RULE])
FIT_NAMED = fit_sine([t for t, _ in LAB_NAMED], [u for _, u in LAB_NAMED])
FIT_HZ27 = fit_sine([t for t, _ in CAL27], [u for _, u in CAL27])
D27 = sum(DIAM27[round(t - LAB_HOUR)] for t, _ in CAL27) / len(CAL27)   # mean diameter of Jupiter, seconds of arc

assert len(LAB) == 28 and len(LAB_RULE) == 16 and len(CAL27) == 44
assert all(u == n for _, u, n in LAB if abs(u) >= LAB_CUT)
assert round(FIT_RULE["T"], 3) == 16.594 and round(FIT_RULE["sT"], 3) == 0.046 and round(FIT_RULE["R"], 2) == 12.03
assert round(FIT_NAMED["T"], 3) == 16.626 and round(FIT_NAMED["sT"], 3) == 0.024
assert round(FIT_HZ27["T"], 3) == 16.598 and round(FIT_HZ27["R"], 2) == 13.18 and round(D27, 2) == 44.95


# ---------------------------------------------------------------------------------------------- Marius
# data/F7/marius-1614/extract: Marius's periods (E1v) and largest distances in minutes (B4v), the modern periods and
# mean distances from JPL Horizons, the fit of the third law, and the latitudes of 1610 to 1614 (Section 4).
M14 = _read(os.path.join(DATA, "F7", "marius-1614", "extract", "marius-1614.csv"))
M14_FIT = {r["quantity"]: float(r["value"]) for r in _read(os.path.join(DATA, "F7", "marius-1614", "extract",
                                                                         "third-law-fit.csv"))}
M14_PTS = [(float(r["marius_largest_distance_arcmin"]), float(r["marius_period_day"])) for r in M14]
M14_MODERN = [(float(r["horizons_mean_distance_diameters"]), float(r["horizons_sidereal_period_day"])) for r in M14]
M14_LAT = _read(os.path.join(DATA, "F7", "marius-1614", "extract", "latitudes-1610-1614.csv"))

assert [a for a, _ in M14_PTS] == [3, 5, 8, 13] and round(M14_FIT["marius_k"], 3) == 1.615
assert round(M14_FIT["horizons_k"], 4) == 1.5001 and len(M14_LAT) == 186

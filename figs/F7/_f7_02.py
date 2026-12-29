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

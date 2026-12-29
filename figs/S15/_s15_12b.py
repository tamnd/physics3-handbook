"""S15, Chapter 12 (Angular momentum), sections 03 and 04: the numbers of the text, checked, and the data and the
shapes that the figures of these sections share. Run this file to print the numbers.

The cases (g is not needed here; angles of turn in radians, rates in rad/s):

- ex:amo-skater-energy (sec:amo-spin-energy; fig:amo-skater, the still of the moving figure amo-skater): the skater
  of ex:amo-skater in sec:amo-conservation, whose moment of inertia falls from 3.5 to 1.0 kg m^2 (round values,
  an estimate) at the start rate of 1.00 turn each second, with no outside torque (SK_*). These are the start
  numbers of amo-skater. The still draws the skater from above, arms out and arms in (TOP_*, rough sizes in metres,
  hands 0.78 m and about 0.2 m from the axis), with bars of I, omega, L and K_rot (BAR_*);
- fig:amo-arms-work: the path of one hand seen from above while the arms come in. The skater is a body plus two
  hands, I(r) = ARM_IB + ARM_C r^2, fitted to I = 3.5 kg m^2 with the hands at 0.78 m and 1.0 kg m^2 at 0.20 m;
  L stays the same, so omega = L/I(r); the hand moves inward at a steady speed u, much faster than a real pull, so
  that the spiral shows (ARM_*). A drawing of the shape, not to scale;
- sec:amo-earth: the spin of the Earth from the NASA Earth Fact Sheet (williams2024earth): mass 5.9722e24 kg,
  volumetric mean radius 6371.000 km, I/(M R^2) = 0.3308, sidereal day 23.9345 h (EAR_*);
- fig:amo-lod and ex:amo-day: the excess length of the day, LOD - 86 400 s, from the IERS series EOP 20 C04
  (refs/iers-eop20c04.yaml), read from data/M1/iers-lod/extract (lod_monthly.csv and fit.json) by a path made from
  __file__ (LOD_*); the tidal rates from stephenson2016 (1.8 ms per century from eclipses, 2.3 ms per century from
  the tides) and williams2016 (2.395 ms per century; the Moon moves away by 38.30 mm per year) (DAY_*);
- ex:amo-earth-orbit: the Earth at its nearest point, 147.1 million km, at 30.29 km/s, and at its furthest point,
  152.1 million km (williams2024earth gives perihelion 147.095 and aphelion 152.100 million km, and the two speeds
  30.29 and 29.29 km/s) (ORB_*);
- fig:amo-kepler (the still of the moving figure amo-kepler): an ellipse with the eccentricity 0.5, far more than
  the 0.0167 of the Earth, and two sectors that the planet sweeps in the same time, one twelfth of a period, found
  from Kepler's equation (KEP_*). These are the start numbers of amo-kepler;
- the answers of chk:amo-spin-energy and chk:amo-earth.
"""

import csv
import json
import math
import os

try:
    import numpy as np
    from phb.figlib import style
except ImportError:  # the numbers below need neither
    np = style = None

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
TAU = 2 * math.pi

# ------------------------------------------------------------------------------------------- section 03
# K_rot = 1/2 I omega^2 = (I omega)^2 / (2 I) = L^2 / (2 I): the same number both ways
for _i, _w in ((3.5, 6.28), (0.020, 10.0), (1.0, 22.0)):
    assert abs(0.5 * _i * _w ** 2 - (_i * _w) ** 2 / (2 * _i)) < 1e-9

# ex:amo-skater-energy, the skater of ex:amo-skater (sec:amo-conservation). The numbers are those of SK_* in
# _s15_12a.py, written here again so that the figures of section 03 do not depend on that helper
SK_I1 = 3.5                   # kg m^2, arms out (round values for a skater, an estimate)
SK_I2 = 1.0                   # kg m^2, arms in
SK_W1 = TAU * 1.00            # rad/s, 1.00 turn each second, the start rate of ex:amo-skater
SK_L = SK_I1 * SK_W1          # kg m^2/s, the same before and after (no outside torque)
SK_W2 = SK_L / SK_I2          # rad/s, eq:amo-conservation
SK_K1 = 0.5 * SK_I1 * SK_W1 ** 2
SK_K2 = 0.5 * SK_I2 * SK_W2 ** 2
SK_WORK = SK_K2 - SK_K1       # J, the work of the pull of the arms on the hands and arms
assert f"{SK_W1:.2f}" == "6.28" and f"{SK_L:.1f}" == "22.0" and f"{SK_W2:.1f}" == "22.0"
assert abs(SK_W2 / SK_W1 - SK_I1 / SK_I2) < 1e-12
assert f"{SK_K1:.1f}" == "69.1" and f"{SK_K2:.0f}" == "242"
assert abs(SK_K2 / SK_K1 - 3.5) < 1e-12                                   # K_rot grows by the factor 3.5
assert abs(SK_K1 - SK_L ** 2 / (2 * SK_I1)) < 1e-9 and abs(SK_K2 - SK_L ** 2 / (2 * SK_I2)) < 1e-9
assert f"{SK_WORK:.0f}" == "173"
# from the printed inputs: L = 22.0 kg m^2/s, then L^2/(2 I)
assert f"{22.0 ** 2 / (2 * 3.5):.1f}" == "69.1" and f"{22.0 ** 2 / 2:.0f}" == "242"
assert f"{242 - 69.1:.0f}" == "173" and f"{242 / 69.1:.2f}" == "3.50"
assert f"{0.5 * 1.0 * 22.0 ** 2:.0f}" == "242"                            # the check by 1/2 I omega^2
# the estimate: 1/2 x 3.5 x 6^2 = 63, about 60 J; 3.5 times that is about 220 J
assert f"{0.5 * 3.5 * 6 ** 2:.0f}" == "63" and f"{3.5 * 63:.0f}" == "220"
# the moving figure amo-skater: start at arms out; I runs from SK_I2 to SK_I1

# fig:amo-skater: the skater from above (metres) and the bars (units of the drawing)
TOP_HAND_OUT = 0.78           # m, a hand from the axis with the arms out
TOP_SHOULDER = 0.19           # m
TOP_HEAD = 0.10               # m, the radius of the head
BAR_LEN = {"I": 0.85 / SK_I1, "w": 1.05 / SK_W2, "L": 0.75 / SK_L, "K": 1.05 / SK_K2}   # length per unit
BAR_ROWS = (("I", SK_I1, SK_I2), ("w", SK_W1, SK_W2), ("L", SK_L, SK_L), ("K", SK_K1, SK_K2))
assert all(a > 0 and b > 0 for _, a, b in BAR_ROWS)
# the printed values beside the bars
BAR_TXT = {"I": ("3.5", "1.0"), "w": (f"{SK_W1:.2f}", f"{SK_W2:.1f}"), "L": (f"{SK_L:.1f}", f"{SK_L:.1f}"),
           "K": (f"{SK_K1:.1f}", f"{SK_K2:.0f}")}
assert BAR_TXT == {"I": ("3.5", "1.0"), "w": ("6.28", "22.0"), "L": ("22.0", "22.0"), "K": ("69.1", "242")}

# fig:amo-arms-work: the skater as a body plus two hands, I(r) = ARM_IB + ARM_C r^2 (kg m^2, r in m)
ARM_R0, ARM_R1 = TOP_HAND_OUT, 0.20                  # m, the hands out and in
ARM_C = (SK_I1 - SK_I2) / (ARM_R0 ** 2 - ARM_R1 ** 2)
ARM_IB = SK_I1 - ARM_C * ARM_R0 ** 2
assert ARM_IB > 0 and abs(ARM_IB + ARM_C * ARM_R1 ** 2 - SK_I2) < 1e-12
ARM_REND = 0.30               # m, the drawn path stops here
ARM_K = 8.5                   # = L/u, in kg m^2 per m: u is chosen so that the spiral is short and clear
ARM_TH0 = math.radians(-35.0)  # the start angle of the hand in the drawing
ARM_S = 0.45                  # the arrows sit at this share of the way in


def arm_i(r):
    return ARM_IB + ARM_C * r * r


def arm_path(n=200, r_end=ARM_REND):
    """Points (x, y, r) of the hand from ARM_R0 in to r_end, turning counterclockwise: d theta = (L/u) dr / I(r)."""
    pts = []
    th = ARM_TH0
    r_prev = ARM_R0
    for i in range(n + 1):
        r = ARM_R0 - (ARM_R0 - r_end) * i / n
        if i:
            th += ARM_K * (r_prev - r) * 0.5 * (1 / arm_i(r_prev) + 1 / arm_i(r))
        pts.append((r * math.cos(th), r * math.sin(th), r))
        r_prev = r
    return pts


def arm_point(s):
    """The hand at the share s of the way from ARM_R0 to ARM_REND: its place, and the unit vector of its velocity.
    The velocity is -u along the radius and omega r = (L/u) u r / I(r) across it."""
    pts = arm_path(400, ARM_R0 - (ARM_R0 - ARM_REND) * s)
    x, y, r = pts[-1]
    er = (x / r, y / r)
    et = (-er[1], er[0])
    vr, vt = -1.0, ARM_K * r / arm_i(r)
    v = (vr * er[0] + vt * et[0], vr * er[1] + vt * et[1])
    n = math.hypot(*v)
    return (x, y), (v[0] / n, v[1] / n)


_p, _v = arm_point(ARM_S)
_pull = (-_p[0] / math.hypot(*_p), -_p[1] / math.hypot(*_p))
ARM_ANGLE = math.degrees(math.acos(_pull[0] * _v[0] + _pull[1] * _v[1]))
_end = arm_path()[-1]
ARM_TURN = math.degrees(math.atan2(_end[1], _end[0]) - ARM_TH0)
assert 55 < ARM_ANGLE < 80    # less than 90 degrees: the pull has a part along the motion, positive work
assert 80 < ARM_TURN < 150    # the hand turns a clear part of a turn while it moves in

# ------------------------------------------------------------------------------------------- section 04
# The spin of the Earth, williams2024earth
EAR_M = 5.9722e24             # kg
EAR_R = 6.371e6               # m, the volumetric mean radius (6371.000 km); \const{R_E_mean} is 6.3710087714e6 m
EAR_K = 0.3308                # I/(M R^2)
EAR_T = 23.9345 * 3600        # s, the sidereal day
EAR_I = EAR_K * EAR_M * EAR_R ** 2
EAR_W = TAU / EAR_T
EAR_L = EAR_I * EAR_W
assert f"{EAR_T:.0f}" == "86164" and f"{EAR_W:.3e}" == "7.292e-05"
assert f"{EAR_I:.2e}" == "8.02e+37" and f"{EAR_I:.1e}" == "8.0e+37"
assert f"{EAR_L:.2e}" == "5.85e+33" and f"{EAR_L:.1e}" == "5.8e+33"
# from the printed inputs: 0.33 x 5.97e24 x (6.37e6)^2, times 7.29e-5
assert f"{0.3308 * 5.97e24 * 6.37e6 ** 2:.1e}" == "8.0e+37"
assert f"{8.0e37 * 7.292e-5:.1e}" == "5.8e+33"
# a uniform ball of the same mass and radius: 0.4 M R^2
assert f"{0.4 * EAR_M * EAR_R ** 2:.2e}" == "9.70e+37" and f"{EAR_K / 0.4:.2f}" == "0.83"

# The IERS record, data/M1/iers-lod/extract
LOD_DIR = os.path.join(ROOT, "data", "M1", "iers-lod", "extract")
with open(os.path.join(LOD_DIR, "lod_monthly.csv"), newline="") as _fh:
    LOD_MONTHS = [(float(r["mid_year"]), float(r["lod_ms"])) for r in csv.DictReader(_fh)]
with open(os.path.join(LOD_DIR, "fit.json")) as _fh:
    LOD_FIT = json.load(_fh)
# the mean over 12 months, centred
LOD_MEAN12 = [(LOD_MONTHS[i][0], sum(m[1] for m in LOD_MONTHS[i - 6:i + 6]) / 12)
              for i in range(6, len(LOD_MONTHS) - 6)]
LOD_TOP = max(LOD_MEAN12, key=lambda m: m[1])
LOD_LOW = min(LOD_MEAN12, key=lambda m: m[1])
assert LOD_MONTHS[0][0] < 1962.1 and LOD_MONTHS[-1][0] > 2026.8 and len(LOD_MONTHS) == 779
assert f"{LOD_TOP[1]:.1f}" == "3.1" and int(LOD_TOP[0]) == 1972
assert f"{LOD_LOW[1]:.1f}" == "-0.3" and int(LOD_LOW[0]) == 2022
assert f"{LOD_FIT['year_mean']['max_ms']:.1f}" == "3.1" and f"{LOD_FIT['year_mean']['min_ms']:.1f}" == "-0.3"
LOD_SWING = LOD_TOP[1] - LOD_LOW[1]
assert f"{LOD_SWING:.1f}" == "3.4"
# the straight line through all the days (fit.json) and through the monthly means (here): both about -4 ms/century
LOD_TREND = LOD_FIT["trend_ms_per_century"]
_n = len(LOD_MONTHS)
_mx = sum(t for t, _ in LOD_MONTHS) / _n
_my = sum(v for _, v in LOD_MONTHS) / _n
LOD_TREND_MONTHS = 100 * (sum((t - _mx) * (v - _my) for t, v in LOD_MONTHS)
                          / sum((t - _mx) ** 2 for t, _ in LOD_MONTHS))
assert f"{LOD_TREND:.1f}" == "-4.2" and abs(LOD_TREND_MONTHS - LOD_TREND) < 0.1
# the season: a wave of one year of about 0.4 ms, and a range of about 1.2 ms in the mean year (2000 to 2026)
assert f"{LOD_FIT['season']['annual_ms']:.1f}" == "0.4" and f"{LOD_FIT['season']['range_ms']:.1f}" == "1.2"
LOD_MEAN = _my

# ex:amo-day: the tidal growth of the day
DAY_RATE = 1.8                # ms per century, the mean from eclipses, 720 BC to AD 2015 (stephenson2016)
DAY_TIDE = (2.3, 2.395)       # ms per century, the tides alone (stephenson2016; williams2016)
DAY_100 = DAY_RATE * 100 / 100
DAY_2000 = DAY_RATE * 2000 / 100
DAY_YEARS = 2026 - 1962       # the years of the IERS record
DAY_REC = DAY_RATE * DAY_YEARS / 100
assert f"{DAY_100:.1f}" == "1.8" and f"{DAY_2000:.0f}" == "36"
assert DAY_YEARS == 64 and f"{DAY_REC:.2f}" == "1.15" and f"{DAY_REC:.1f}" == "1.2"
assert f"{LOD_SWING / DAY_REC:.1f}" == "3.0"          # the swing of the record is three times the tidal growth
assert f"{LOD_TREND * DAY_YEARS / 100:.1f}" == "-2.7"  # the line through the record changes by -2.7 ms in 64 years
assert f"{3.4 / 1.15:.1f}" == "3.0" and f"{4.2 * 0.64:.1f}" == "2.7"
# the 12-month means of the record to 3 figures, from the printed values
assert f"{LOD_TOP[1]:.2f}" == "3.14" and f"{LOD_LOW[1]:.2f}" == "-0.29" and f"{LOD_SWING:.2f}" == "3.43"
assert f"{3.14 + 0.29:.2f}" == "3.43" and f"{0.64 * 1.8:.2f}" == "1.15" and f"{3.43 / 1.15:.1f}" == "3.0"
assert f"{20 * 1.8:.0f}" == "36" and f"{36e-3 / 86400:.1e}" == "4.2e-07"   # 36 ms is 4 parts in 10 million
assert f"{DAY_TIDE[1] - DAY_RATE:.1f}" == "0.6" and f"{DAY_TIDE[0] - DAY_RATE:.1f}" == "0.5"
MOON_RECEDE = 38.30           # mm per year, lunar laser ranging (williams2016)
assert f"{MOON_RECEDE:.1f}" == "38.3" and f"{MOON_RECEDE * 100 / 1000:.1f}" == "3.8"   # 3.8 m in a century

# ex:amo-earth-orbit
ORB_R1 = 147.1                # million km, nearest (early January)
ORB_R2 = 152.1                # million km, furthest (early July)
ORB_V1 = 30.29                # km/s
ORB_V2 = ORB_V1 * ORB_R1 / ORB_R2
assert f"{ORB_V2:.2f}" == "29.29" and f"{ORB_V2:.3f}" == "29.294"
assert f"{30.29 * 147.095 / 152.100:.2f}" == "29.29"     # with the six figures of the fact sheet
assert f"{ORB_R1 / ORB_R2:.4f}" == "0.9671" and f"{ORB_V1 - ORB_V2:.2f}" == "1.00"
assert f"{ORB_V1 * ORB_R1:.0f}" == f"{ORB_V2 * ORB_R2:.0f}" == "4456"
assert f"{ORB_R2 / ORB_R1:.3f}" == "1.034"                  # r2 is about 3 % larger
# the estimate: 147/152 is about 0.97, 3 % less: 30.3 less 0.9, about 29.4
assert 29.3 < 30.3 * (1 - 0.03) < 29.5

# fig:amo-kepler: an ellipse with e = 0.5, the Sun at the focus at the origin, perihelion on the +x side
KEP_E = 0.5
KEP_A = 1.55                  # the semimajor axis in the drawing
KEP_B = KEP_A * math.sqrt(1 - KEP_E ** 2)
KEP_N = 12                    # one sector is a twelfth of a period


def kepler_pos(mean_anomaly):
    """The place of the planet at the mean anomaly M (radians from perihelion), from Kepler's equation
    M = E - e sin E (Newton's method). The Sun is at the origin, the perihelion on the +x axis."""
    E = mean_anomaly
    for _ in range(50):
        E -= (E - KEP_E * math.sin(E) - mean_anomaly) / (1 - KEP_E * math.cos(E))
    return (KEP_A * (math.cos(E) - KEP_E), KEP_B * math.sin(E))


def kepler_sector(m0, m1, n=60):
    """The sector swept from mean anomaly m0 to m1: the Sun, then points along the orbit."""
    return [(0.0, 0.0)] + [kepler_pos(m0 + (m1 - m0) * i / n) for i in range(n + 1)]


def poly_area(pts):
    return 0.5 * abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1])))


KEP_SECT = (kepler_sector(-math.pi / KEP_N, math.pi / KEP_N, 400),
            kepler_sector(math.pi - math.pi / KEP_N, math.pi + math.pi / KEP_N, 400))
_full = math.pi * KEP_A * KEP_B / KEP_N
assert all(abs(poly_area(s) / _full - 1) < 2e-4 for s in KEP_SECT)       # equal areas, each a twelfth
KEP_R1 = KEP_A * (1 - KEP_E)
KEP_R2 = KEP_A * (1 + KEP_E)
assert abs(math.hypot(*kepler_pos(0.0)) - KEP_R1) < 1e-12 and abs(math.hypot(*kepler_pos(math.pi)) - KEP_R2) < 1e-12
KEP_VRATIO = KEP_R2 / KEP_R1  # v1/v2 = r2/r1 (eq:amo-kepler)
assert f"{KEP_VRATIO:.2f}" == "3.00"

# ------------------------------------------------------------------------------------------- the checks
CHK_SE = {
    1: f"{2.0 ** 2 / (2 * 0.40):.1f}",                           # L = 2.0 kg m^2/s, I = 0.40 kg m^2: J
    2: f"{4.0 / 2.0:.0f}",                                       # I from 4.0 to 2.0 kg m^2: K_rot times 2
    3: f"{2.0:.0f}",                                             # same L, I_A = 2 I_B: K_B = 2 K_A
    "5out": f"{100 / 3:.0f}",                                    # 100 J with the arms in, I three times as large
    "5work": f"{100 / 3 - 100:.0f}",                             # the work of the arms as they go out
}
assert abs(0.5 * 0.40 * (2.0 / 0.40) ** 2 - 5.0) < 1e-12
assert CHK_SE == {1: "5.0", 2: "2", 3: "2", "5out": "33", "5work": "-67"}
assert abs((1.0 ** 2 / (2 * 1.0)) / (1.0 ** 2 / (2 * 2.0)) - 2.0) < 1e-12             # K = L^2/(2I), I_B = I_A/2
CHK_EA = {
    1: f"{0.01 * EAR_T:.0f}",                                    # I falls by 1 %: T = TAU I / L falls by 1 %, s
    "1min": f"{0.01 * EAR_T / 60:.0f}",
    2: f"{MOON_RECEDE * 1000 / 1000:.1f}",                       # 1000 years at 38.3 mm a year, m
    3: f"{9 / 1.8 * 100:.0f}",                                   # 9 ms at 1.8 ms per century, years
    5: f"{51 * 1.0e8 / 5.0e9:.2f}",                              # a comet: 51 km/s at 1.0e8 km; speed at 5.0e9 km
}
assert CHK_EA == {1: "862", "1min": "14", 2: "38.3", 3: "500", 5: "1.02"}
# the comet's 51 km/s agrees with energy for these two distances: v1 = sqrt(2 GM r2 / (r1 (r1 + r2)))
assert abs(math.sqrt(2 * 1.32712e20 * 5.0e12 / (1.0e11 * 5.1e12)) / 1e3 - 51.0) < 0.05


# ------------------------------------------------------------------------------------------- shapes
def unit(a):
    return np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])


if __name__ == "__main__":
    print(f"skater: L = {SK_L:.4f} kg m^2/s, w2 = {SK_W2:.4f} rad/s, K1 = {SK_K1:.3f} J, K2 = {SK_K2:.3f} J, "
          f"ratio {SK_K2 / SK_K1:.4f}, work {SK_WORK:.3f} J")
    print(f"arms: I_body {ARM_IB:.3f}, c {ARM_C:.3f}, path turns {ARM_TURN:.1f} deg, angle pull to motion "
          f"{ARM_ANGLE:.1f} deg")
    print(f"earth: I = {EAR_I:.4e} kg m^2, w = {EAR_W:.5e} rad/s, L = {EAR_L:.4e} kg m^2/s, T = {EAR_T:.1f} s")
    print(f"lod: {len(LOD_MONTHS)} months, top {LOD_TOP[1]:.3f} ms at {LOD_TOP[0]:.2f}, low {LOD_LOW[1]:.3f} ms at "
          f"{LOD_LOW[0]:.2f}, swing {LOD_SWING:.3f} ms, trend days {LOD_TREND:.3f}, months {LOD_TREND_MONTHS:.3f} "
          f"ms/century, mean {LOD_MEAN:.3f} ms")
    print(f"day: 100 yr {DAY_100:.2f} ms, 2000 yr {DAY_2000:.1f} ms, {DAY_YEARS} yr {DAY_REC:.3f} ms")
    print(f"orbit: v2 = {ORB_V2:.4f} km/s, v1 r1 = {ORB_V1 * ORB_R1:.2f}, v2 r2 = {ORB_V2 * ORB_R2:.2f}")
    print(f"kepler: e {KEP_E}, a {KEP_A}, b {KEP_B:.4f}, sector areas "
          f"{[round(poly_area(s) / _full, 5) for s in KEP_SECT]}, v ratio {KEP_VRATIO:.3f}")
    print("checks:", CHK_SE, CHK_EA)

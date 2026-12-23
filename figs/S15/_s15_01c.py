"""S15, Chapter 1, problems (part W3): the numbers of exercises.md and solutions.md, shared by the figures
s15-01-exr-... . Run this file to print every number that the problems and solutions give; the asserts check the
numbers as the text prints them. g is \\const{g}, 9.81 m/s^2. All bodies, pulls, slopes and throws are made-up cases.
The phone readings of PHONE are SIMULATED.

ROAD SIGN (exr:fan-road-sign, fig:fan-exr-road-sign): a sign of 20 %: the road rises 20 m for each 100 m along the
level, tan = 0.20, angle 11.31 degrees. A bus drives 350 m along the road: it rises 68.6 m and moves 343.2 m along the
level. 100 % is 45 degrees. Read as 20 m for each 100 m along the road: sin = 0.20, 11.54 degrees, 0.23 degrees more.

TREE (exr:fan-tree, fig:fan-exr-tree): eyes 1.50 m above level ground, 15.0 m from the tree, the top at 40 degrees:
15 tan 40 = 12.586 m, the tree 14.09 m. One degree more, 41 degrees: 13.039 m, 0.453 m more. A tower: 25 degrees, then
30.0 m closer 40 degrees: D = 30 tan 40 / (tan 40 - tan 25) = 67.53 m from the first point, height above the eyes
D tan 25 = 31.49 m, so 33.0 m with the eyes.

BARGE (exr:fan-barge): a rope pull of 400 N at 20 degrees to the canal: 375.9 N along, 136.8 N across. At 10
degrees: 393.9 N and 69.5 N. Components 450 N and 120 N: 465.7 N at 14.93 degrees.

RING (exr:fan-ring, fig:fan-exr-ring): a ring on a floor, seen from above, three ropes. A: 300 N at 0 degrees; B: 400
N at 100 degrees. A + B = (230.54, 393.92) N, 456.4 N at 59.66 degrees. C must pull with 456.4 N at 239.66 degrees,
that is 59.66 degrees below the negative x axis (south of west).

HAMMOCK (exr:fan-hammock, fig:fan-exr-hammock): a person of 60 kg at rest in a light hammock; the left rope rises to
its tree at 30 degrees above the horizontal, the right rope at 50 degrees. F_g = 588.6 N. T1 cos 30 = T2 cos 50 and
T1 sin 30 + T2 sin 50 = F_g give T1 = 384.2 N (left), T2 = 517.6 N (right); the horizontal component of each 332.7 N.
Two equal ropes: each tension equals the weight when sin = 1/2, at 30 degrees.

SLIP TEST (exr:fan-slip-test): soles on wet tiles slip at 31 and 17 degrees: mu_s = 0.601 and 0.306. A roof at 25
degrees needs mu_s of at least tan 25 = 0.466.

SKIER (exr:fan-skier, fig:fan-exr-skier): 72 kg on a straight slope of 18 degrees. F_g = 706.32 N, F_par = 218.3 N,
F_perp = F_N = 671.8 N. mu_k = 0.060: friction 40.30 N, a = 2.47 m/s^2; no friction 3.03 m/s^2. After 50 m from rest:
15.7 m/s. Stand still with mu_s = 0.10: up to 5.71 degrees.

SAND (exr:fan-sand-pile): mu_s = 0.65 between grains: the side at 33.0 degrees. A cone 6.0 m across: height 1.95 m,
volume pi r^2 h / 3 = 18.4 m^3, at 1600 kg/m^3 a mass of 29 400 kg, about 3 loads of 10 t.

SUITCASE (exr:fan-suitcase, fig:fan-exr-suitcase): 18 kg on a carpet, mu_k = 0.40, a strap. F_g = 176.58 N. A pull of
80 N at 35 degrees: up 45.89 N, F_N = 130.69 N, friction 52.28 N, forward 65.53 N, net 13.25 N, a = 0.736 m/s^2. The
pull for a steady speed F = mu_k F_g / (cos + mu_k sin): at 0, 10, 20, 30, 40 and 50 degrees 70.6, 67.0, 65.6, 66.3,
69.0 and 74.4 N; least at atan(0.40) = 21.8 degrees, 65.58 N, 5.05 N (7.2 %) less than at 0 degrees.

PUSH (exr:fan-push-or-pull): a box of 20 kg, mu_k = 0.50, pushed by a stick at theta below the horizontal: F_N = F_g +
F sin, steady speed F = mu_k F_g / (cos - mu_k sin). At 30 degrees: push 159.2 N against a pull of 87.9 N. No push
moves the box when tan >= 1 / mu_k = 2, at 63.4 degrees or more.

LONG JUMP (exr:fan-long-jump): 9.0 m/s at 20 degrees, a point that lands at the take-off height, no air: v_0x = 8.457
m/s, v_0y = 3.078 m/s, t = 0.628 s, H = 0.483 m, R = 5.31 m. At 45 degrees: 8.26 m.

HOSE (exr:fan-hose, fig:fan-exr-hose): water leaves a nozzle at ground level at 12 m/s, a pot 10.0 m away on level
ground: sin 2 theta = 0.68125, theta = 21.47 or 68.53 degrees; t = 0.896 s and 2.277 s; H = 0.983 m and 6.36 m. The
farthest reach 14.68 m at 45 degrees.

RANGE AND HEIGHT (exr:fan-range-height): H / R = tan / 4. H = 3.0 m and R = 12.0 m: 45 degrees. H = 1.2 m, R = 6.0 m:
tan = 0.8, 38.66 degrees, v_0 = 7.77 m/s. H = R at tan = 4, 75.96 degrees.

GALILEO (exr:fan-galileo-table): rows of data/S15/galileo-1638-range-table at 45, 50, 60, 70, 75 and 80 degrees
against 10000 sin 2 theta. A gun with 2400 m at 45 degrees: 1543 m at 20 and 70 degrees; 1200 m at 15 and 75 degrees.

SHOT (exr:fan-shot-speed): a release height of 2.0 m, no air, and a release speed that falls with the angle,
v_0 = 14.0 m/s - 0.060 m/s per degree times theta (a made-up straight line of the kind that Linthorne fitted). Ranges
at 30, 35, 40 and 45 degrees; the best angle from a scan in steps of 1 degree. With the fixed speed of 14 m/s the best
angle is 42 degrees (sec:fan-launch-angle).

CLAIMS (exr:fan-claims, fig:fan-exr-claims): a box of 80 N on a slope of 25 degrees: F_N = 72.5 N, F_par = 33.8 N.
A rope pull of 50 N at 40 degrees: 38.3 N and 32.1 N. A ball kicked at 18 m/s and 35 degrees: 14.7 m/s at the top.

PHONE (exr:fan-phone-tilts, fig:fan-exr-phone, SIMULATED): a phone on a hinged board, the tilt read on a protractor
at 10, 20, 30, 40 and 50 degrees, readings along 1.70, 3.34, 4.94, 6.28, 7.52 and across 9.62, 9.26, 8.48, 7.47,
6.30 m/s^2. along / sin: 9.79, 9.77, 9.88, 9.77, 9.82; Pythagoras 9.77, 9.84, 9.81, 9.76, 9.81, mean 9.80; the angle
from tan = along / across 10.0, 19.8, 30.2, 40.1, 50.0 degrees; a straight line of along against sin: slope 9.82
m/s^2, crossing -0.00. A scatter of 0.03 m/s^2 hides a tilt below asin(0.03 / 9.81) = 0.18 degrees. Along the board g sin + a scatter of 0.03 m/s^2, across g cos + a scatter of 0.03
m/s^2, rounded to 0.01 m/s^2. random.Random(1531).gauss.
"""

import math
import random
import statistics

G = 9.81


def cosd(t):
    return math.cos(math.radians(t))


def sind(t):
    return math.sin(math.radians(t))


def tand(t):
    return math.tan(math.radians(t))


def atand(x):
    return math.degrees(math.atan(x))


def asind(x):
    return math.degrees(math.asin(x))


def f(x, n):
    return f"{x:.{n}f}"


# ------------------------------------------------------------------------------------------------ ROAD SIGN
RS_G, RS_S = 0.20, 350.0
RS_T = atand(RS_G)
RS_H, RS_D = RS_S * sind(RS_T), RS_S * cosd(RS_T)
RS_T2 = asind(RS_G)
assert f(RS_T, 2) == "11.31" and f(RS_H, 1) == "68.6" and f(RS_D, 1) == "343.2"
assert f(RS_T2, 2) == "11.54" and f(RS_T2 - RS_T, 2) == "0.23"

# ------------------------------------------------------------------------------------------------ TREE
TR_EYE, TR_D, TR_T = 1.50, 15.0, 40.0
TR_UP = TR_D * tand(TR_T)
TR_H = TR_EYE + TR_UP
TR_UP41 = TR_D * tand(TR_T + 1)
TW_T1, TW_T2, TW_W = 25.0, 40.0, 30.0
TW_D = TW_W * tand(TW_T2) / (tand(TW_T2) - tand(TW_T1))
TW_UP = TW_D * tand(TW_T1)
assert abs(TW_UP - (TW_D - TW_W) * tand(TW_T2)) < 1e-9
assert f(TR_UP, 2) == "12.59" and f(TR_H, 2) == "14.09" and f(TR_UP41 - TR_UP, 2) == "0.45"
assert f(TW_D, 1) == "67.5" and f(TW_UP, 1) == "31.5" and f(TW_UP + TR_EYE, 1) == "33.0"

# ------------------------------------------------------------------------------------------------ BARGE
BG_F, BG_T, BG_T2 = 400.0, 20.0, 10.0
BG_X, BG_Y = BG_F * cosd(BG_T), BG_F * sind(BG_T)
BG_X2, BG_Y2 = BG_F * cosd(BG_T2), BG_F * sind(BG_T2)
BG_C = (450.0, 120.0)
BG_CF, BG_CT = math.hypot(*BG_C), atand(BG_C[1] / BG_C[0])
assert f(BG_X, 1) == "375.9" and f(BG_Y, 1) == "136.8" and f(BG_X2, 1) == "393.9" and f(BG_Y2, 1) == "69.5"
assert f(BG_CF, 1) == "465.7" and f(BG_CT, 1) == "14.9"

# ------------------------------------------------------------------------------------------------ RING
RG_A, RG_B, RG_TB = 300.0, 400.0, 100.0
RG_SUM = (RG_A + RG_B * cosd(RG_TB), RG_B * sind(RG_TB))
RG_F = math.hypot(*RG_SUM)
RG_T = math.degrees(math.atan2(RG_SUM[1], RG_SUM[0]))
assert f(RG_B * cosd(RG_TB), 1) == "-69.5" and f(RG_B * sind(RG_TB), 1) == "393.9"
assert f(RG_SUM[0], 1) == "230.5" and f(RG_F, 0) == "456" and f(RG_T, 1) == "59.7"

# ------------------------------------------------------------------------------------------------ HAMMOCK
HM_M, HM_T1, HM_T2 = 60.0, 30.0, 50.0
HM_FG = HM_M * G
HM_F1 = HM_FG * cosd(HM_T2) / (sind(HM_T1) * cosd(HM_T2) + sind(HM_T2) * cosd(HM_T1))
HM_F2 = HM_F1 * cosd(HM_T1) / cosd(HM_T2)
assert abs(HM_F1 * sind(HM_T1) + HM_F2 * sind(HM_T2) - HM_FG) < 1e-9
assert f(HM_FG, 1) == "588.6" and f(HM_F1, 0) == "384" and f(HM_F2, 0) == "518"
assert f(HM_F1 * cosd(HM_T1), 0) == "333"

# ------------------------------------------------------------------------------------------------ SLIP TEST
ST_A, ST_B, ST_ROOF = 31.0, 17.0, 25.0
assert f(tand(ST_A), 2) == "0.60" and f(tand(ST_B), 2) == "0.31" and f(tand(ST_ROOF), 2) == "0.47"

# ------------------------------------------------------------------------------------------------ SKIER
SK_M, SK_T, SK_MUK, SK_MUS, SK_S = 72.0, 18.0, 0.060, 0.10, 50.0
SK_FG = SK_M * G
SK_PAR, SK_PERP = SK_FG * sind(SK_T), SK_FG * cosd(SK_T)
SK_FF = SK_MUK * SK_PERP
SK_A = (SK_PAR - SK_FF) / SK_M
SK_A0 = G * sind(SK_T)
SK_V = math.sqrt(2 * SK_A * SK_S)
assert f(SK_FG, 1) == "706.3" and f(SK_PAR, 0) == "218" and f(SK_PERP, 0) == "672" and f(SK_FF, 1) == "40.3"
assert f(SK_A, 2) == "2.47" and f(SK_A0, 2) == "3.03" and f(SK_V, 1) == "15.7" and f(atand(SK_MUS), 1) == "5.7"

# ------------------------------------------------------------------------------------------------ SAND
SD_MU, SD_W, SD_RHO = 0.65, 6.0, 1600.0
SD_T = atand(SD_MU)
SD_H = SD_W / 2 * SD_MU
SD_V = math.pi * (SD_W / 2) ** 2 * SD_H / 3
SD_MASS = SD_RHO * SD_V
assert f(SD_T, 0) == "33" and f(SD_H, 2) == "1.95" and f(SD_V, 1) == "18.4" and round(SD_MASS, -2) == 29400

# ------------------------------------------------------------------------------------------------ SUITCASE
SC_M, SC_MU, SC_F, SC_T = 18.0, 0.40, 80.0, 35.0
SC_FG = SC_M * G
SC_UP = SC_F * sind(SC_T)
SC_FN = SC_FG - SC_UP
SC_FF = SC_MU * SC_FN
SC_FWD = SC_F * cosd(SC_T)
SC_NET = SC_FWD - SC_FF
SC_A = SC_NET / SC_M


def sc_pull(t, mu=SC_MU, fg=SC_FG):
    """The pull at t degrees above the floor that keeps the suitcase sliding at a steady speed."""
    return mu * fg / (cosd(t) + mu * sind(t))


SC_ANGLES = (0, 10, 20, 30, 40, 50)
SC_PULLS = [sc_pull(t) for t in SC_ANGLES]
SC_BEST = atand(SC_MU)
assert f(SC_FG, 2) == "176.58" and f(SC_UP, 1) == "45.9" and f(SC_FN, 1) == "130.7" and f(SC_FF, 1) == "52.3"
assert f(SC_FWD, 1) == "65.5" and f(SC_NET, 1) == "13.3" and f(SC_A, 2) == "0.74"
assert [f(x, 1) for x in SC_PULLS] == ["70.6", "67.0", "65.6", "66.3", "69.0", "74.4"]
assert f(SC_BEST, 1) == "21.8" and f(sc_pull(SC_BEST), 1) == "65.6"
assert all(sc_pull(SC_BEST) <= sc_pull(k / 10) + 1e-12 for k in range(0, 900))

# ------------------------------------------------------------------------------------------------ PUSH
PU_M, PU_MU, PU_T = 20.0, 0.50, 30.0
PU_FG = PU_M * G
PU_PUSH = PU_MU * PU_FG / (cosd(PU_T) - PU_MU * sind(PU_T))
PU_PULL = sc_pull(PU_T, PU_MU, PU_FG)
PU_JAM = atand(1 / PU_MU)
assert f(PU_PUSH, 0) == "159" and f(PU_PULL, 1) == "87.9" and f(PU_JAM, 1) == "63.4"

# ------------------------------------------------------------------------------------------------ LONG JUMP


def launch(v0, t):
    """v_0x, v_0y, the time of flight, the greatest height and the range on level ground, no air."""
    vx, vy = v0 * cosd(t), v0 * sind(t)
    tf = 2 * vy / G
    return vx, vy, tf, vy * vy / (2 * G), vx * tf


LJ = launch(9.0, 20.0)
LJ45 = launch(9.0, 45.0)
assert [f(x, 3) for x in LJ[:4]] == ["8.457", "3.078", "0.628", "0.483"] and f(LJ[4], 2) == "5.31"
assert f(LJ45[4], 2) == "8.26"

# ------------------------------------------------------------------------------------------------ HOSE
HO_V, HO_R = 12.0, 10.0
HO_S2 = G * HO_R / HO_V ** 2
HO_T1 = asind(HO_S2) / 2
HO_T2 = 90.0 - HO_T1
HO_1, HO_2 = launch(HO_V, HO_T1), launch(HO_V, HO_T2)
assert abs(HO_1[4] - HO_R) < 1e-9 and abs(HO_2[4] - HO_R) < 1e-9
assert f(HO_S2, 5) == "0.68125" and f(HO_T1, 1) == "21.5" and f(HO_T2, 1) == "68.5"
assert f(HO_1[2], 2) == "0.90" and f(HO_2[2], 2) == "2.28" and f(HO_1[3], 2) == "0.98" and f(HO_2[3], 1) == "6.4"
assert f(HO_V ** 2 / G, 1) == "14.7"

# ------------------------------------------------------------------------------------------------ RANGE AND HEIGHT
RH_T2 = atand(4 * 1.2 / 6.0)
RH_V = math.sqrt(G * 6.0 / sind(2 * RH_T2))
assert abs(launch(RH_V, RH_T2)[3] - 1.2) < 1e-9 and abs(launch(RH_V, RH_T2)[4] - 6.0) < 1e-9
assert f(RH_T2, 1) == "38.7" and f(RH_V, 2) == "7.77" and f(atand(4.0), 1) == "76.0"

# ------------------------------------------------------------------------------------------------ GALILEO
GT_ROWS = ((45, 10000), (50, 9848), (60, 8659), (70, 6428), (75, 5000), (80, 3420))
GT_SIN = [10000 * sind(2 * t) for t, _ in GT_ROWS]
GT_DIFF = [a - round(s) for (_, a), s in zip(GT_ROWS, GT_SIN, strict=True)]
GT_R45 = 2400.0
assert GT_DIFF == [0, 0, -1, 0, 0, 0]
assert f(GT_R45 * 6428 / 10000, 0) == "1543" and GT_R45 * 5000 / 10000 == 1200

# ------------------------------------------------------------------------------------------------ SHOT
SH_H, SH_V0, SH_K = 2.0, 14.0, 0.060


def shot_v(t):
    return SH_V0 - SH_K * t


def shot_range(v0, h, t):
    """The range of a launch from the height h above level ground, no air: x where y comes back to 0."""
    vx, vy = v0 * cosd(t), v0 * sind(t)
    return vx * (vy + math.sqrt(vy * vy + 2 * G * h)) / G


SH_ANGLES = (30, 35, 40, 45)
SH_R = [shot_range(shot_v(t), SH_H, t) for t in SH_ANGLES]
SH_BEST = max(range(10, 60), key=lambda k: shot_range(shot_v(k), SH_H, k))
SH_FIX = [shot_range(SH_V0, SH_H, t) for t in SH_ANGLES]
assert [f(x, 1) for x in SH_R] == ["16.0", "16.0", "15.6", "14.8"] and SH_BEST == 33
assert [f(x, 1) for x in SH_FIX] == ["20.3", "21.3", "21.8", "21.8"]

# ------------------------------------------------------------------------------------------------ CLAIMS
CL_FG, CL_T, CL_F, CL_FT, CL_V, CL_VT = 80.0, 25.0, 50.0, 40.0, 18.0, 35.0
assert f(CL_FG * cosd(CL_T), 1) == "72.5" and f(CL_FG * sind(CL_T), 1) == "33.8"
assert f(CL_F * cosd(CL_FT), 1) == "38.3" and f(CL_F * sind(CL_FT), 1) == "32.1" and f(CL_V * cosd(CL_VT), 1) == "14.7"

# ------------------------------------------------------------------------------------------------ PHONE (SIMULATED)
PH_SEED, PH_SCATTER = 1531, 0.03
PH_T = (10, 20, 30, 40, 50)


def _phone():
    rng = random.Random(PH_SEED)
    al = [round(G * sind(t) + rng.gauss(0, PH_SCATTER), 2) for t in PH_T]
    ac = [round(G * cosd(t) + rng.gauss(0, PH_SCATTER), 2) for t in PH_T]
    return al, ac


PH_ALONG, PH_ACROSS = _phone()
PH_GS = [a / sind(t) for a, t in zip(PH_ALONG, PH_T, strict=True)]
PH_GC = [a / cosd(t) for a, t in zip(PH_ACROSS, PH_T, strict=True)]
PH_PY = [math.hypot(a, b) for a, b in zip(PH_ALONG, PH_ACROSS, strict=True)]
PH_TAN = [atand(a / b) for a, b in zip(PH_ALONG, PH_ACROSS, strict=True)]
PH_X = [sind(t) for t in PH_T]


def _fit(xs, ys):
    s, c = statistics.linear_regression(xs, ys)
    return s, c


def _fit0(xs, ys):
    return sum(x * y for x, y in zip(xs, ys, strict=True)) / sum(x * x for x in xs)


PH_FIT = _fit(PH_X, PH_ALONG)
PH_FIT0 = _fit0(PH_X, PH_ALONG)
PH_SMALL = asind(PH_SCATTER / G)
assert PH_ALONG == [1.70, 3.34, 4.94, 6.28, 7.52] and PH_ACROSS == [9.62, 9.26, 8.48, 7.47, 6.30]
assert [f(x, 2) for x in PH_GS] == ["9.79", "9.77", "9.88", "9.77", "9.82"]
assert [f(x, 2) for x in PH_PY] == ["9.77", "9.84", "9.81", "9.76", "9.81"]
assert [f(x, 1) for x in PH_TAN] == ["10.0", "19.8", "30.2", "40.1", "50.0"]
assert f(PH_FIT[0], 2) == "9.82" and f(PH_FIT[1], 2) == "-0.00" and f(statistics.mean(PH_PY), 2) == "9.80"
assert f(PH_SMALL, 2) == "0.18"

if __name__ == "__main__":
    print(f"road sign: {RS_T:.4f} deg, h {RS_H:.3f} m, d {RS_D:.3f} m, sin reading {RS_T2:.4f} deg, "
          f"diff {RS_T2 - RS_T:.4f}")
    print(f"tree: up {TR_UP:.4f} m, tree {TR_H:.4f} m, at 41 deg {TR_UP41:.4f} (+{TR_UP41 - TR_UP:.4f}); "
          f"tower D {TW_D:.4f} m, up {TW_UP:.4f} m, with eyes {TW_UP + TR_EYE:.4f} m")
    print(f"barge: {BG_X:.3f}, {BG_Y:.3f}; at 10 deg {BG_X2:.3f}, {BG_Y2:.3f}; from components {BG_CF:.3f} N "
          f"at {BG_CT:.3f} deg")
    print(f"ring: B ({RG_B * cosd(RG_TB):.3f}, {RG_B * sind(RG_TB):.3f}), sum ({RG_SUM[0]:.3f}, {RG_SUM[1]:.3f}), "
          f"{RG_F:.3f} N at {RG_T:.3f} deg; C at {RG_T + 180:.3f} deg")
    print(f"hammock: F_g {HM_FG:.3f}, T1 {HM_F1:.3f}, T2 {HM_F2:.3f}, horizontal {HM_F1 * cosd(HM_T1):.3f}, "
          f"ups {HM_F1 * sind(HM_T1):.3f} + {HM_F2 * sind(HM_T2):.3f}")
    print(f"slip test: tan31 {tand(ST_A):.4f}, tan17 {tand(ST_B):.4f}, tan25 {tand(ST_ROOF):.4f}")
    print(f"skier: F_g {SK_FG:.3f}, par {SK_PAR:.3f}, perp {SK_PERP:.3f}, friction {SK_FF:.3f}, a {SK_A:.4f}, "
          f"a0 {SK_A0:.4f}, v {SK_V:.3f}, stand {atand(SK_MUS):.3f} deg")
    print(f"sand: {SD_T:.3f} deg, h {SD_H:.3f} m, V {SD_V:.3f} m^3, mass {SD_MASS:.1f} kg")
    print(f"suitcase: F_g {SC_FG:.3f}, up {SC_UP:.3f}, F_N {SC_FN:.3f}, friction {SC_FF:.3f}, fwd {SC_FWD:.3f}, "
          f"net {SC_NET:.3f}, a {SC_A:.4f}")
    print("  steady pulls:", ", ".join(f"{t} deg {p:.3f}" for t, p in zip(SC_ANGLES, SC_PULLS, strict=True)),
          f"best {SC_BEST:.3f} deg {sc_pull(SC_BEST):.3f} N, saving {SC_PULLS[0] - sc_pull(SC_BEST):.3f} N "
          f"({100 * (1 - sc_pull(SC_BEST) / SC_PULLS[0]):.2f} %)")
    print(f"push: F_g {PU_FG:.3f}, push {PU_PUSH:.3f}, pull {PU_PULL:.3f}, jam {PU_JAM:.3f} deg")
    print(f"long jump: {[round(x, 4) for x in LJ]}, at 45 {LJ45[4]:.4f}")
    print(f"hose: sin2t {HO_S2:.5f}, angles {HO_T1:.4f}, {HO_T2:.4f}; t {HO_1[2]:.4f}, {HO_2[2]:.4f}; "
          f"H {HO_1[3]:.4f}, {HO_2[3]:.4f}; reach {HO_V ** 2 / G:.4f}")
    print(f"range-height: 38.66? {RH_T2:.4f} deg, v0 {RH_V:.4f}, sin2t {sind(2 * RH_T2):.5f}, H=R at {atand(4):.4f}")
    print("galileo:", [(t, a, round(s, 2), d) for (t, a), s, d in zip(GT_ROWS, GT_SIN, GT_DIFF, strict=True)],
          f"2400 x 0.6428 = {GT_R45 * 0.6428:.2f}")
    print("shot:", [(t, round(shot_v(t), 2), round(r, 3), round(rf, 3))
                    for t, r, rf in zip(SH_ANGLES, SH_R, SH_FIX, strict=True)], "best", SH_BEST,
          round(shot_range(shot_v(SH_BEST), SH_H, SH_BEST), 3))
    print(f"claims: {CL_FG * cosd(CL_T):.3f}, {CL_FG * sind(CL_T):.3f}, {CL_F * cosd(CL_FT):.3f}, "
          f"{CL_F * sind(CL_FT):.3f}, {CL_V * cosd(CL_VT):.3f}")
    print("phone (SIMULATED):")
    for t, a, b, gs, gc, p, tt in zip(PH_T, PH_ALONG, PH_ACROSS, PH_GS, PH_GC, PH_PY, PH_TAN, strict=True):
        print(f"  {t} deg: along {a:.2f}, across {b:.2f}, along/sin {gs:.3f}, across/cos {gc:.3f}, "
              f"pyth {p:.3f}, atan {tt:.3f}")
    print(f"  fit slope {PH_FIT[0]:.4f} intercept {PH_FIT[1]:.4f}; through origin {PH_FIT0:.4f}; "
          f"mean pyth {statistics.mean(PH_PY):.4f}; smallest tilt {PH_SMALL:.3f} deg")

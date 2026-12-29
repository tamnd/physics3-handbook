"""S15, Chapter 13 (Fluids in motion), the lab (sec:flu-bottle-lab), the misconceptions (sec:flu-misconceptions)
and their end matter: every number, checked. Run this file to print the numbers.

g = 9.81 m/s^2; fresh water 1000 kg/m^3; the air 101 kPa. Every printed string is asserted. Where the text works
on with a rounded result, the rounded value is checked too.

- the bottle of the lab: 1.5 L, 9.0 cm across, three holes 3.5 mm across at 3, 9 and 15 cm above its bottom, a
  water mark 20 cm above its bottom, filled to 1 cm above the mark, on a box 10 cm high at the end of the tray
  (LAB_*). The jet of a hole at the depth h and the height H reaches R = 2 sqrt(h H) (ex:flu-jet);
- surface tension: the pressure in a jet of radius r is higher than p0 by gamma/r, with gamma = 0.0728 N/m for
  water at 20 C (OpenStax College Physics 2e, Table 11.3). For r = 1.75 mm that is 42 Pa, the pressure of 0.42 cm
  of water; the jet narrows after the hole, so the model takes 0.5 cm: v^2 = 2 g (h - 0.5 cm) (ST_*);
- the fall of the level through one open hole, by continuity, and what it does to R (LEV_*);
- a jet that leaves at a small angle above the level: the exact range of a launch, and the small-angle share
  theta sqrt(h/H) (tilt_range, TILT_*);
- the simulated readings (tbl:flu-lab-readings, fig:flu-lab-plot): R = LAB_C * 2 sqrt((h - LAB_ST) H) plus a
  Gaussian scatter of LAB_SIGMA, three runs for each hole, seed LAB_SEED, rounded to 0.1 cm. LAB_C = 0.98 (the
  loss at the hole) and LAB_ST = 0.5 cm (surface tension) are choices of the model, stated as such in the text;
  they are not measured coefficients (LAB_*);
- the reading errors: 0.5 cm in R and 0.3 cm in h and H, and the share each gives to the ratio R/(2 sqrt(h H))
  (ERR_*);
- chk:flu-bottle-lab (CHK_*);
- the quick tests of the four misconceptions (MIS_*);
- the problems exr:flu-lab-ratio (RAT_*), exr:flu-lab-level (LVL_*), exr:flu-lab-tall (TAL_*, simulated with the
  seed TAL_SEED), exr:flu-lab-tilt (TLT_*), exr:flu-mis-hose (HOS_*) and exr:flu-mis-flask (FLS_*).
"""

import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from _s15_13b import G, RHO, area  # noqa: E402

P0 = 101e3                    # Pa, the air


def s(x, fmt):
    return format(x, fmt)


def r_theory(h, hh):
    """ex:flu-jet: the range of a level jet from a hole at the depth h and the height hh."""
    return 2 * math.sqrt(h * hh)


def tilt_range(h, hh, deg):
    """The exact range of a jet that leaves at sqrt(2 g h), deg degrees above the level, from the height hh."""
    v = math.sqrt(2 * G * h)
    th = math.radians(deg)
    vx, vy = v * math.cos(th), v * math.sin(th)
    t = (vy + math.sqrt(vy * vy + 2 * G * hh)) / G
    return vx * t


def simulate(seed, hs, hhs, c, sigma, n=3, st=0.0):
    """n runs of R (m) for each hole, rounded to 0.1 cm: c * 2 sqrt((h - st) H) plus a Gaussian scatter sigma."""
    rng = random.Random(seed)
    out = []
    for h, hh in zip(hs, hhs):
        out.append(tuple(round(c * r_theory(h - st, hh) + rng.gauss(0.0, sigma), 3) for _ in range(n)))
    return tuple(out)


# ------------------------------------------------------------------------------------------- the bottle
LAB_DB = 0.090                # m, the bottle across
LAB_DH = 0.0035               # m, each hole across
LAB_HOLES = (0.03, 0.09, 0.15)  # m above the bottom of the bottle
LAB_MARK = 0.20               # m above the bottom, the water mark
LAB_FILL = 0.21               # m above the bottom, filled to 1 cm above the mark
LAB_STAND = 0.10              # m, the box
LAB_TRAY = 0.40               # m, the length of the tray
LAB_H = tuple(round(LAB_MARK - y, 2) for y in LAB_HOLES)         # the depths, bottom hole first
LAB_HH = tuple(round(LAB_STAND + y, 2) for y in LAB_HOLES)       # heights above the tray
LAB_D = LAB_MARK + LAB_STAND
LAB_RTH = tuple(r_theory(h, hh) for h, hh in zip(LAB_H, LAB_HH))
LAB_V = tuple(math.sqrt(2 * G * h) for h in LAB_H)
LAB_AB = area(LAB_DB)
LAB_AH = area(LAB_DH)
LAB_VOL = LAB_AB * LAB_FILL                                      # m^3 of water when filled

# surface tension: the extra pressure gamma/r in the jet, as a depth of water, and the share of R it costs
LAB_GAMMA = 0.0728            # N/m, water at 20 C [@urone2022, Section 11.8, Table 11.3]
ST_P = LAB_GAMMA / (LAB_DH / 2)                                  # Pa
ST_HEAD = ST_P / (RHO * G)                                       # m of water
LAB_ST = 0.005                # m, the depth used up in the model: a little above ST_HEAD, the jet narrows
ST_SHARE = tuple(1 - math.sqrt(1 - LAB_ST / h) for h in LAB_H)

# the level falls: Q = A v at the hole, and Q = A_bottle * (rate of fall)
LEV_Q = tuple(LAB_AH * v for v in LAB_V)
LEV_RATE = tuple(q / LAB_AB for q in LEV_Q)                      # m/s
LEV_5S = tuple(5 * r for r in LEV_RATE)                          # m in 5 s

# the tilt
TILT_1 = tuple(tilt_range(h, hh, 1.0) / r_theory(h, hh) - 1 for h, hh in zip(LAB_H, LAB_HH))
TILT_SMALL = tuple(math.radians(1.0) * math.sqrt(h / hh) for h, hh in zip(LAB_H, LAB_HH))

# the simulated readings
LAB_SEED = 1349
LAB_C = 0.98
LAB_SIGMA = 0.004
LAB_RUNS = simulate(LAB_SEED, LAB_H, LAB_HH, LAB_C, LAB_SIGMA, st=LAB_ST)
LAB_MEAN = tuple(sum(r) / len(r) for r in LAB_RUNS)
LAB_RATIO = tuple(m / t for m, t in zip(LAB_MEAN, LAB_RTH))
LAB_MODEL = tuple(LAB_C * math.sqrt(1 - LAB_ST / h) for h in LAB_H)  # the ratio of the model without scatter

# the reading errors, as shares of the ratio
ERR_R, ERR_HH = 0.005, 0.003
ERR_SR = tuple(ERR_R / m for m in LAB_MEAN)
ERR_SH = tuple(0.5 * ERR_HH / h for h in LAB_H)
ERR_SHH = tuple(0.5 * ERR_HH / hh for hh in LAB_HH)
ERR_SUM = tuple(a + b + c for a, b, c in zip(ERR_SR, ERR_SH, ERR_SHH))


LEV_R5 = math.sqrt((LAB_H[0] - LEV_5S[0]) / LAB_H[0])            # bottom hole: share of R left after 5 s
TILT_2 = tuple(tilt_range(h, hh, 2.0) / r_theory(h, hh) - 1 for h, hh in zip(LAB_H, LAB_HH))
TILT_M2 = tuple(tilt_range(h, hh, -2.0) / r_theory(h, hh) - 1 for h, hh in zip(LAB_H, LAB_HH))
TILT_SMALL2 = tuple(math.radians(2.0) * math.sqrt(h / hh) for h, hh in zip(LAB_H, LAB_HH))

# chk:flu-bottle-lab
CHK_V2 = math.sqrt(2 * G * 0.10)
CHK_R2 = r_theory(0.10, 0.25)
CHK_RATIO3 = 30.4 / 31.6
CHK_R4 = (r_theory(0.12, 0.19), r_theory(0.10, 0.19))
CHK_S5 = (0.003 / 0.05, 0.003 / 0.17)

# the misconceptions
MIS_V2 = 0.60 * 3
MIS_DP = 0.5 * RHO * (MIS_V2 ** 2 - 0.60 ** 2)
MIS_P2 = 120e3 - MIS_DP
MIS_OAK = 12 / 0.016
MIS_MARBLE = 5.0e-3 / 2.0e-6
MIS_CAN = RHO * G * 0.25

# exr:flu-lab-ratio
RAT_V = math.sqrt(2 * G * 0.15)
RAT_T = math.sqrt(2 * 0.20 / G)
RAT_R = r_theory(0.15, 0.20)
RAT_RUNS = (0.330, 0.336, 0.332)
RAT_MEAN = sum(RAT_RUNS) / 3
RAT_RATIO = round(RAT_MEAN, 3) / round(RAT_R, 3)

# exr:flu-lab-level: a bottle 10.0 cm across, a hole 4.0 mm across, h = 0.20 m, H = 0.12 m
LVL_AB, LVL_AH = area(0.100), area(0.0040)
LVL_V = math.sqrt(2 * G * 0.20)
LVL_Q = LVL_AH * LVL_V
LVL_RATE = LVL_Q / LVL_AB
LVL_T = 0.020 / LVL_RATE
LVL_R = (r_theory(0.20, 0.12), r_theory(0.18, 0.12))
LVL_SHARE = LVL_R[1] / LVL_R[0]

# exr:flu-lab-tall: a tall jar with straight sides on a box 8 cm high, holes at 5, 13 and 21 cm, mark at 28 cm,
# simulated with the model of the lab
TAL_SEED = 2146
TAL_C = LAB_C
TAL_SIGMA = 0.005
TAL_H = (0.23, 0.15, 0.07)
TAL_HH = (0.13, 0.21, 0.29)
TAL_RUNS = simulate(TAL_SEED, TAL_H, TAL_HH, TAL_C, TAL_SIGMA, st=LAB_ST)
TAL_RTH = tuple(r_theory(h, hh) for h, hh in zip(TAL_H, TAL_HH))
TAL_MEAN = tuple(round(sum(r) / 3, 3) for r in TAL_RUNS)
TAL_RATIO = tuple(m / round(t, 3) for m, t in zip(TAL_MEAN, TAL_RTH))
TAL_ERR = tuple(0.005 / m + 0.0015 / h + 0.0015 / hh for m, h, hh in zip(TAL_MEAN, TAL_H, TAL_HH))

# exr:flu-mis-hose: a hose 2.0 cm across at 0.90 m/s, a nozzle 0.70 cm across
HOS_VJ = 0.90 * (2.0 / 0.70) ** 2
HOS_Q = area(0.020) * 0.90
HOS_DP = 0.5 * RHO * (HOS_VJ ** 2 - 0.90 ** 2)
HOS_HAND = 0.5 * RHO * HOS_VJ ** 2

# exr:flu-mis-flask: the same bottom 0.020 m^2 and the same depth 0.18 m
FLS_P = RHO * G * 0.18
FLS_F = FLS_P * 0.020
FLS_WCAN = RHO * 0.020 * 0.18 * G
FLS_WFLASK = RHO * 1.8e-3 * G
FLS_V = math.sqrt(2 * G * 0.18)


# ------------------------------------------------------------------------------------------- the checks
# the lab: depths, heights, ranges from theory, jet speeds (sec:flu-bottle-lab)
assert LAB_H == (0.17, 0.11, 0.05) and LAB_HH == (0.13, 0.19, 0.25) and s(LAB_D, ".2f") == "0.30"
assert [s(r * 100, ".1f") for r in LAB_RTH] == ["29.7", "28.9", "22.4"]
assert max(LAB_RTH) < LAB_TRAY and max(LAB_RTH) < LAB_D
assert [s(v, ".2f") for v in LAB_V] == ["1.83", "1.47", "0.99"]
assert s(LAB_VOL * 1000, ".1f") == "1.3" and LAB_VOL < 1.5e-3                 # the bottle holds the water
# the level falls: the hole of 9.6 mm^2, Q at the bottom hole, the rates, 5 s, the share of R left
assert s(LAB_AH * 1e6, ".1f") == "9.6" and s(LAB_AB * 1e4, ".1f") == "63.6"
assert s(LEV_Q[0], ".2e") == "1.76e-05" and s(LEV_Q[0] * 1e6, ".1f") == "17.6"
assert [s(r * 1000, ".1f") for r in LEV_RATE] == ["2.8", "2.2", "1.5"]
assert s(LEV_5S[0] * 100, ".1f") == "1.4" and s(LEV_R5, ".2f") == "0.96"
assert s(1.76e-5 / 6.36e-3 * 1000, ".1f") == "2.8"                     # from the printed numbers
assert s(17 - 1.4, ".1f") == "15.6" and s(math.sqrt(15.6 / 17), ".2f") == "0.96"
# a tilt of 1 degree up: about 2 % for the bottom hole, under 1 % for the top hole; the small-angle share agrees
assert [s(x * 100, ".0f") for x in TILT_1] == ["2", "1", "1"] and s(TILT_1[2] * 100, ".1f") == "0.8"
assert all(abs(a - b) < 0.0006 for a, b in zip(TILT_1, TILT_SMALL))
# surface tension: 42 Pa ("about 40 Pa"), 0.42 cm of water ("about 0.4 cm"), the model takes 0.5 cm;
# it costs 1.5 % of R at h = 17 cm, 2.3 % at 11 cm and 5.1 % ("about 5 %") at 5 cm
assert s(ST_P, ".1f") == "41.6" and s(ST_P, ".0f") == "42" and s(ST_HEAD * 1000, ".1f") == "4.2"
assert ST_HEAD < LAB_ST < 1.25 * ST_HEAD
assert [s(x * 100, ".1f") for x in ST_SHARE] == ["1.5", "2.3", "5.1"]
assert s(0.5 / 5 * 100, ".0f") == "10" and s(0.5 / 17 * 100, ".0f") == "3"
assert [s(x, ".2f") for x in LAB_MODEL] == ["0.97", "0.96", "0.93"]
# the simulated readings, their means and ratios; the printed means give the same ratios
assert LAB_RUNS == ((0.293, 0.287, 0.285), (0.280, 0.280, 0.275), (0.210, 0.203, 0.211))
assert [s(m * 100, ".1f") for m in LAB_MEAN] == ["28.8", "27.8", "20.8"]
assert [s(x, ".2f") for x in LAB_RATIO] == ["0.97", "0.96", "0.93"]
assert [s(m / t, ".2f") for m, t in ((28.8, 29.7), (27.8, 28.9), (20.8, 22.4))] == ["0.97", "0.96", "0.93"]
assert [s(1 - x, ".2f") for x in LAB_RATIO] == ["0.03", "0.04", "0.07"]             # 3 to 7 % short
# the errors: 1.7 + 0.9 + 1.2 = 3.8 % for the bottom hole, 3.9 % (middle), 6.0 % for the top hole (about 4, 4, 6)
assert [s(x * 100, ".1f") for x in ERR_SR] == ["1.7", "1.8", "2.4"]
assert [s(x * 100, ".1f") for x in ERR_SH] == ["0.9", "1.4", "3.0"]
assert [s(x * 100, ".1f") for x in ERR_SHH] == ["1.2", "0.8", "0.6"]
assert [s(x * 100, ".1f") for x in ERR_SUM] == ["3.8", "3.9", "6.0"]
assert [s(x * 100, ".0f") for x in ERR_SUM] == ["4", "4", "6"]
assert s(0.5 / 28.8 * 100, ".1f") == "1.7" and s(0.3 / 17 * 100, ".1f") == "1.8" and s(0.3 / 13 * 50, ".1f") == "1.2"
assert s(0.3 / 5 * 100, ".0f") == "6"

# chk:flu-bottle-lab
assert s(CHK_V2, ".2f") == "1.40" and s(CHK_R2 * 100, ".1f") == "31.6" and s(CHK_RATIO3, ".2f") == "0.96"
assert [s(x * 100, ".1f") for x in CHK_R4] == ["30.2", "27.6"] and s(30.2 - 27.6, ".1f") == "2.6"
assert s((1 - CHK_R4[1] / CHK_R4[0]) * 100, ".0f") == "9"
assert s(CHK_S5[0] * 100, ".0f") == "6" and s(CHK_S5[1] * 100, ".1f") == "1.8"
assert s(CHK_S5[0] * 50, ".0f") == "3" and s(CHK_S5[1] * 50, ".1f") == "0.9"

# the misconceptions
assert s(MIS_V2, ".1f") == "1.8" and s(MIS_DP, ".0f") == "1440" and s(MIS_P2 / 1e3, ".0f") == "119"
assert MIS_OAK == 750.0 and MIS_MARBLE == 2500.0
assert s(MIS_CAN / 1e3, ".2f") == "2.45" and s((P0 + MIS_CAN) / 1e3, ".0f") == "103"

# exr:flu-lab-ratio
assert s(RAT_V, ".2f") == "1.72" and s(RAT_T, ".3f") == "0.202" and s(RAT_R * 100, ".1f") == "34.6"
assert s(1.72 * 0.202 * 100, ".1f") == "34.7"                    # from the rounded numbers: 34.6 within rounding
assert s(RAT_MEAN * 100, ".1f") == "33.3" and s(RAT_RATIO, ".2f") == "0.96"

# exr:flu-lab-level
assert s(LVL_AB * 1e3, ".2f") == "7.85" and s(LVL_AH * 1e5, ".2f") == "1.26" and s(LVL_V, ".2f") == "1.98"
assert s(LVL_Q, ".2e") == "2.49e-05" and s(LVL_Q * 6e4, ".2f") == "1.49"
assert s(LVL_RATE * 1000, ".1f") == "3.2" and s(LVL_T, ".1f") == "6.3"
assert [s(x * 100, ".1f") for x in LVL_R] == ["31.0", "29.4"] and s(LVL_SHARE, ".2f") == "0.95"
assert s(math.sqrt(0.9), ".3f") == "0.949"

# exr:flu-lab-tall (simulated with the model of the lab)
assert TAL_RUNS == ((0.337, 0.333, 0.334), (0.342, 0.342, 0.338), (0.268, 0.266, 0.269))
assert [s(x * 100, ".1f") for x in TAL_RTH] == ["34.6", "35.5", "28.5"]
assert [s(x * 100, ".1f") for x in TAL_MEAN] == ["33.5", "34.1", "26.8"]
assert [s(x, ".2f") for x in TAL_RATIO] == ["0.97", "0.96", "0.94"]
assert [s(x * 100, ".0f") for x in TAL_ERR] == ["3", "3", "5"]
assert max(TAL_RTH) < LAB_TRAY
# the printed parts of the errors of the tall jar (bottom hole) and of the other problems
assert s(0.5 / 33.5 * 100, ".1f") == "1.5" and s(0.3 / 23 * 100, ".1f") == "1.3"
assert s(0.15 / 23 * 100, ".1f") == "0.7" and s(0.15 / 13 * 100, ".1f") == "1.2"
assert s(RAT_V * RAT_T, ".3f") == "0.346" and s(1.72 * 0.202, ".3f") == "0.347"
assert s(LVL_RATE, ".2e") == "3.17e-03" and s(0.020 / 3.17e-3, ".1f") == "6.3"
assert s(math.sqrt(0.18 / 0.20), ".2f") == "0.95" and s(29.4 / 31.0, ".2f") == "0.95"
assert s(area(0.020), ".2e") == "3.14e-04" and s(0.5 * RHO * 0.90 ** 2, ".0f") == "405"
assert s(FLS_P, ".0f") == "1766" and s(FLS_F - FLS_WFLASK, ".1f") == "17.7" and s(35.3 - 17.7, ".1f") == "17.6"
assert s(0.0349 * 1.144, ".3f") == "0.040" and s(29.7 * 1.040, ".1f") == "30.9" and s(33.3 / 34.6, ".2f") == "0.96"
assert s(30.4 / 31.6, ".3f") == "0.962"

# exr:flu-lab-tilt: 2 degrees, small-angle shares 4.0, 2.7 and 1.6 %, the exact shares agree to 0.1 %; 2 degrees down
assert [s(x * 100, ".1f") for x in TILT_SMALL2] == ["4.0", "2.7", "1.6"]
assert [s(x * 100, ".1f") for x in TILT_2] == ["4.0", "2.6", "1.5"]
assert all(abs(a - b) < 0.0011 for a, b in zip(TILT_2, TILT_SMALL2))
assert [s(x * 100, ".1f") for x in TILT_M2] == ["-4.0", "-2.7", "-1.6"]
# exr:flu-lab-tilt: the factors sqrt(h/H) of the three holes and 2 degrees in radians
assert [s(math.sqrt(h / hh), ".3f") for h, hh in zip(LAB_H, LAB_HH)] == ["1.144", "0.761", "0.447"]
assert s(math.radians(2.0), ".4f") == "0.0349" and s(math.sqrt(0.17 / 0.13), ".3f") == "1.144"
assert s(tilt_range(0.17, 0.13, 2.0) * 100, ".1f") == "30.9"

# exr:flu-mis-hose
assert s(HOS_VJ, ".2f") == "7.35" and s(HOS_Q, ".2e") == "2.83e-04" and s(HOS_Q * 6e4, ".1f") == "17.0"
assert s(HOS_DP / 1e3, ".1f") == "26.6" and s((P0 + HOS_DP) / 1e3, ".0f") == "128"
assert s(HOS_HAND / 1e3, ".1f") == "27.0" and s((P0 + HOS_HAND) / 1e3, ".0f") == "128"
assert s(0.5 * RHO * 7.35 ** 2 / 1e3, ".1f") == "27.0" and s(0.5 * RHO * 0.90 ** 2, ".0f") == "405"

# exr:flu-mis-flask
assert s(FLS_P / 1e3, ".2f") == "1.77" and s(FLS_F, ".1f") == "35.3"
assert s(FLS_WCAN, ".1f") == "35.3" and s(FLS_WFLASK, ".1f") == "17.7" and s(FLS_V, ".2f") == "1.88"
assert abs(0.020 * 0.18 - 3.6e-3) < 1e-12


def report():
    print("h", LAB_H, "H", LAB_HH, "D", s(LAB_D, ".2f"))
    print("Rth cm", [s(r * 100, ".1f") for r in LAB_RTH], "v", [s(v, ".2f") for v in LAB_V])
    print("Ab", s(LAB_AB, ".3e"), "Ah", s(LAB_AH, ".3e"), "Ah mm2", s(LAB_AH * 1e6, ".1f"))
    print("Q", [s(q, ".2e") for q in LEV_Q], "rate mm/s", [s(r * 1000, ".1f") for r in LEV_RATE])
    print("5 s cm", [s(x * 100, ".2f") for x in LEV_5S], "R share left", s(LEV_R5, ".3f"))
    print("tilt 1", [s(x * 100, ".2f") for x in TILT_1], [s(x * 100, ".2f") for x in TILT_SMALL])
    print("tilt 2", [s(x * 100, ".2f") for x in TILT_2], [s(x * 100, ".2f") for x in TILT_SMALL2],
          "-2", [s(x * 100, ".2f") for x in TILT_M2])
    print("runs cm", [[s(x * 100, ".1f") for x in r] for r in LAB_RUNS])
    print("mean cm", [s(m * 100, ".1f") for m in LAB_MEAN], "ratio", [s(x, ".3f") for x in LAB_RATIO])
    print("err R", [s(x * 100, ".1f") for x in ERR_SR], "h", [s(x * 100, ".1f") for x in ERR_SH],
          "H", [s(x * 100, ".1f") for x in ERR_SHH], "sum", [s(x * 100, ".1f") for x in ERR_SUM])
    print("st", s(ST_P, ".2f"), s(ST_HEAD * 1000, ".2f"), [s(x * 100, ".2f") for x in ST_SHARE],
          "model", [s(x, ".4f") for x in LAB_MODEL], "vol L", s(LAB_VOL * 1000, ".3f"))
    print("chk", s(CHK_V2, ".2f"), s(CHK_R2 * 100, ".1f"), s(CHK_RATIO3, ".3f"),
          [s(x * 100, ".1f") for x in CHK_R4], s(1 - CHK_R4[1] / CHK_R4[0], ".3f"), CHK_S5)
    print("mis", s(MIS_V2, ".2f"), s(MIS_DP, ".0f"), s(MIS_P2 / 1e3, ".2f"), MIS_OAK, MIS_MARBLE, s(MIS_CAN, ".1f"))
    print("rat", s(RAT_V, ".3f"), s(RAT_T, ".4f"), s(RAT_R * 100, ".2f"), s(RAT_MEAN * 100, ".2f"), s(RAT_RATIO, ".3f"))
    print("lvl", s(LVL_Q, ".3e"), s(LVL_Q * 6e4, ".2f"), s(LVL_RATE * 1000, ".2f"), s(LVL_T, ".2f"),
          [s(x * 100, ".2f") for x in LVL_R], s(LVL_SHARE, ".3f"), s(LVL_AB, ".3e"), s(LVL_AH, ".3e"), s(LVL_V, ".3f"))
    print("tal runs", [[s(x * 100, ".1f") for x in r] for r in TAL_RUNS], "th", [s(x * 100, ".1f") for x in TAL_RTH],
          "mean", [s(x * 100, ".1f") for x in TAL_MEAN], "ratio", [s(x, ".3f") for x in TAL_RATIO],
          "err", [s(x * 100, ".1f") for x in TAL_ERR])
    print("hos", s(HOS_VJ, ".3f"), s(HOS_Q, ".3e"), s(HOS_Q * 6e4, ".2f"), s(HOS_DP, ".0f"), s(HOS_HAND, ".0f"))
    print("fls", s(FLS_P, ".1f"), s(FLS_F, ".2f"), s(FLS_WCAN, ".2f"), s(FLS_WFLASK, ".2f"), s(FLS_V, ".3f"))


if __name__ == "__main__":
    report()

"""S15, Chapter 12 (Angular momentum), end matter: the numbers of the summary, the problems and the solutions,
checked, and the data of the two problem figures. Run this file to print the numbers.

Angles of turn in radians, rates in rad/s, counterclockwise positive. Every printed string is asserted, and each one
comes from unrounded values unless the comment says that it uses the printed inputs.

- the answers of the five check boxes (chk:amo-ready, chk:amo-angular-momentum, chk:amo-conservation,
  chk:amo-spin-energy, chk:amo-earth), computed again here and compared with CHK_* of _s15_12a.py and _s15_12b.py;
- the numbers of the summary, compared with the helpers of the sections;
- exr:amo-car-post: a car of 1200 kg at 15 m/s on a straight road that passes 8.0 m from a post (CAR_*);
- exr:amo-grinder: a grinding wheel, a solid disc of 2.0 kg and radius 0.10 m, brought from rest to 300 rad/s by a
  steady net torque of 0.60 N m, then stopped by a friction torque of 0.050 N m (GR_*);
- exr:amo-merry-go-round: a merry-go-round, a solid disc of 150 kg and radius 1.6 m, at 1.2 rad/s with a child of
  30 kg at the rim, who walks in to 0.40 m from the axis (MG_*);
- exr:amo-clay-ring: a turntable with I = 0.060 kg m^2 at 4.0 rad/s on a smooth axle; a thin ring of clay, 1.0 kg
  and radius 0.20 m, drops on it, centred (CR_*);
- exr:amo-one-second: the day one second longer at 1.8 and at 2.3 ms per century, and the lag of the turn of the
  Earth behind an atomic clock in one year when the day is 3.1 ms longer than 86 400 s (OS_*);
- exr:amo-powers: the spin angular momentum of the Earth, 5.85e33 kg m^2/s (EAR_L of _s15_12b.py), against a car
  wheel as a solid disc of 20 kg and radius 0.30 m at 25 m/s; and the torque of the tides from 2.3 ms per century
  (PW_*);
- exr:amo-lod-years (fig:amo-exr-lod-years): the yearly means of the excess length of the day, the means of the
  monthly means of each full year 1962 to 2025 of the IERS series EOP 20 C04 (refs/iers-eop20c04.yaml), read from
  data/M1/iers-lod/extract/lod_monthly.csv by a path made from __file__; the table gives every tenth year from
  1965 (LY_*);
- exr:amo-mars-areas (fig:amo-exr-mars-areas): Mars at 207 and 249 million km from the Sun (williams2025mars:
  perihelion 206.650 and aphelion 249.261 million km, speeds 26.50 and 21.97 km/s). The speed at the nearest point
  comes from energy, v1 = sqrt(2 GM r2/(r1 (r1 + r2))) with GM = 1.327e20 m^3/s^2 for the Sun (MA_*).
"""

import csv
import math
import os

from _s15_12a import CHK_AM, CHK_CONS, CHK_READY, DISC_L, DISC_TAU, SK_L, SK_W2, ang_mom, ang_mom_point
from _s15_12b import (CHK_EA, CHK_SE, DAY_RATE, EAR_I, EAR_L, EAR_T, MOON_RECEDE, SK_K1, SK_K2, SK_WORK)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
PI = math.pi
GM_SUN = 1.327e20             # m^3/s^2, G times the mass of the Sun
DAY = 86400.0                 # s
YEAR = 365.25 * DAY           # s
CENTURY = 100 * YEAR          # s


def s(x, fmt):
    return format(x, fmt)


def vis_viva_near(r1, r2):
    """The speed at the nearest point r1 of an orbit about the Sun whose furthest point is r2 (m, m/s)."""
    return math.sqrt(2 * GM_SUN * r2 / (r1 * (r1 + r2)))


# ------------------------------------------------------------------------------------------- check boxes
# chk:amo-ready
assert s(20 * 0.40, ".1f") == "8.0" == CHK_READY[1]
assert s(2 * PI * 60 / 60, ".2f") == "6.28" == CHK_READY[2]
assert (s(0.5 * 4.0 * 0.10**2, ".3f"), s(0.5 * 0.020 * 10**2, ".1f")) == ("0.020", "1.0") == (CHK_READY["3I"],
                                                                                               CHK_READY["3K"])
assert (s(0.50 * 2.0, ".1f"), s(1.0 / (0.50 + 0.50), ".1f")) == ("1.0", "1.0") == (CHK_READY["4p"], CHK_READY["4v"])
assert s(30 * 0.40, ".0f") == "12" == CHK_READY[5]
# chk:amo-angular-momentum
assert s(0.40 * 5.0, ".1f") == "2.0" == CHK_AM[1]
assert s(0.10 * 4.0 * 0.80, ".2f") == "0.32" == CHK_AM["2L"] == CHK_AM["2Iw"]
assert (s(0.10 * 0.80**2, ".3f"), s(4.0 / 0.80, ".1f"), s(0.064 * 5.0, ".2f")) == ("0.064", "5.0", "0.32")
assert s(0.50 * 2.0 * 0.30, ".2f") == "0.30" == CHK_AM[3]
assert s(0.010 * 50 / 2.0, ".2f") == "0.25" == CHK_AM[4]
assert s(-0.20 * 3.0, ".2f") == "-0.60" == CHK_AM[5]
# chk:amo-conservation
assert s(2.0 * 4.0 / 0.80, ".0f") == "10" == CHK_CONS[1]
assert (s(0.030 * 12, ".2f"), s(0.36 / 0.040, ".1f")) == ("0.36", "9.0") and CHK_CONS[2] == "9.0"
assert CHK_CONS[4] == "3"
# chk:amo-spin-energy
assert s(2.0**2 / (2 * 0.40), ".1f") == "5.0" == CHK_SE[1]
assert s(4.0 / 2.0, ".0f") == "2" == CHK_SE[2] and CHK_SE[3] == "2"
assert (s(100 / 3, ".0f"), s(100 / 3 - 100, ".0f")) == ("33", "-67") == (CHK_SE["5out"], CHK_SE["5work"])
# chk:amo-earth
assert (s(0.01 * EAR_T, ".0f"), s(0.01 * EAR_T / 60, ".0f")) == ("862", "14") == (CHK_EA[1], CHK_EA["1min"])
assert s(1000 * 38.3e-3, ".1f") == "38.3" == CHK_EA[2]
assert s(9 / 1.8 * 100, ".0f") == "500" == CHK_EA[3]
assert (s(51 * 1.0e8 / 5.0e9, ".2f"), s(51 * 1.0e8 / 5.0e9, ".1f")) == ("1.02", "1.0") and CHK_EA[5] == "1.02"
assert s(vis_viva_near(1.0e11, 5.0e12) / 1e3, ".0f") == "51"          # 51 km/s agrees with energy

# ------------------------------------------------------------------------------------------- the summary
assert (s(DISC_L, ".3f"), s(DISC_TAU, ".3f")) == ("0.675", "-0.225")
assert (s(SK_L, ".1f"), s(SK_W2, ".1f"), s(SK_W2 / (2 * PI), ".2f")) == ("22.0", "22.0", "3.50")
assert (s(SK_K1, ".1f"), s(SK_K2, ".0f"), s(SK_WORK, ".0f")) == ("69.1", "242", "173")
assert (s(EAR_I, ".3g"), s(EAR_L, ".3g")) == ("8.02e+37", "5.85e+33")
assert DAY_RATE == 1.8 and s(MOON_RECEDE, ".1f") == "38.3"
assert s(30.29 * 147.1 / 152.1, ".2f") == "29.29"

# ------------------------------------------------------------------------------------------- exr:amo-car-post
CAR_M, CAR_V, CAR_RP = 1200.0, 15.0, 8.0
CAR_P = CAR_M * CAR_V
CAR_L = ang_mom_point(CAR_M, CAR_V, CAR_RP)
assert (s(CAR_P, ".0f"), s(CAR_L, ".3g"), s(CAR_L, ".2g")) == ("18000", "1.44e+05", "1.4e+05")
# 60 m further on, the distance to the post is larger, but r_perp is still 8.0 m
CAR_R60 = math.hypot(60.0, CAR_RP)
assert s(CAR_R60, ".1f") == "60.5"

# ------------------------------------------------------------------------------------------- exr:amo-grinder
GR_M, GR_R, GR_W, GR_TAU, GR_FR = 2.0, 0.10, 300.0, 0.60, 0.050
GR_I = 0.5 * GR_M * GR_R**2
GR_L = ang_mom(GR_I, GR_W)
GR_T = GR_L / GR_TAU
GR_TSTOP = GR_L / GR_FR
assert (s(GR_I, ".3f"), s(GR_L, ".1f"), s(GR_T, ".1f"), s(GR_TSTOP, ".0f")) == ("0.010", "3.0", "5.0", "60")
assert s(GR_TAU / GR_I, ".0f") == "60" and s(300 / 60, ".1f") == "5.0"        # the check by tau = I alpha

# ------------------------------------------------------------------------------------------- exr:amo-merry-go-round
MG_M, MG_R, MG_W1, MG_MC, MG_RIN = 150.0, 1.6, 1.2, 30.0, 0.40
MG_ID = 0.5 * MG_M * MG_R**2
MG_I1 = MG_ID + MG_MC * MG_R**2
MG_I2 = MG_ID + MG_MC * MG_RIN**2
MG_L = MG_I1 * MG_W1
MG_W2 = MG_L / MG_I2
MG_K1 = 0.5 * MG_I1 * MG_W1**2
MG_K2 = 0.5 * MG_I2 * MG_W2**2
assert (s(MG_ID, ".0f"), s(MG_MC * MG_R**2, ".1f"), s(MG_I1, ".1f")) == ("192", "76.8", "268.8")
assert (s(MG_MC * MG_RIN**2, ".1f"), s(MG_I2, ".1f"), s(MG_L, ".1f")) == ("4.8", "196.8", "322.6")
assert (s(MG_W2, ".2f"), s(MG_W2 / MG_W1, ".2f")) == ("1.64", "1.37")
assert (s(MG_K1, ".0f"), s(MG_K2, ".0f"), s(MG_K2 - MG_K1, ".0f")) == ("194", "264", "71")
assert (s(MG_K1, ".1f"), s(MG_K2, ".1f"), s(MG_K2 - MG_K1, ".1f")) == ("193.5", "264.3", "70.8")  # as printed
assert s(268.8 * 1.2, ".2f") == "322.56" and s(322.56 / 196.8, ".2f") == "1.64"
assert (s(1000 / 1.8 * 100, ".2g"), s(1000 / 2.3 * 100, ".2g")) == ("5.6e+04", "4.3e+04")  # 56 000 and 43 000 years
assert abs(MG_K2 / MG_K1 - MG_I1 / MG_I2) < 1e-12
# from the printed inputs: 322.6/196.8, then 1/2 I omega^2 with the printed omega_2
assert s(322.6 / 196.8, ".2f") == "1.64" and s(0.5 * 196.8 * 1.64**2, ".0f") == "265"
assert s(322.6**2 / (2 * 196.8), ".0f") == "264"                          # L^2/(2 I) from the printed L

# ------------------------------------------------------------------------------------------- exr:amo-clay-ring
CR_IT, CR_W1, CR_M, CR_R = 0.060, 4.0, 1.0, 0.20
CR_IR = CR_M * CR_R**2
CR_L = CR_IT * CR_W1
CR_W2 = CR_L / (CR_IT + CR_IR)
CR_K1 = 0.5 * CR_IT * CR_W1**2
CR_K2 = 0.5 * (CR_IT + CR_IR) * CR_W2**2
CR_LOSS = CR_K1 - CR_K2
assert (s(CR_IR, ".3f"), s(CR_L, ".2f"), s(CR_W2, ".1f")) == ("0.040", "0.24", "2.4")
assert (s(CR_K1, ".2f"), s(CR_K2, ".3f"), s(CR_K2, ".2f"), s(CR_LOSS, ".2f")) == ("0.48", "0.288", "0.29", "0.19")
assert s(100 * CR_LOSS / CR_K1, ".0f") == "40" and abs(CR_LOSS / CR_K1 - CR_IR / (CR_IT + CR_IR)) < 1e-12
assert s(CR_K2 / CR_K1, ".2f") == "0.60" and s(CR_L**2 / (2 * 0.100), ".3f") == "0.288"

# ------------------------------------------------------------------------------------------- exr:amo-one-second
OS_C18 = 1000 / 1.8           # centuries for 1000 ms
OS_C23 = 1000 / 2.3
assert (s(OS_C18, ".0f"), s(100 * OS_C18, ".2g"), s(100 * OS_C23, ".2g")) == ("556", "5.6e+04", "4.3e+04")
OS_LAG = 3.1e-3 * 365         # s in one year
assert s(OS_LAG, ".2f") == "1.13" and s(OS_LAG, ".1f") == "1.1"

# ------------------------------------------------------------------------------------------- exr:amo-powers
PW_M, PW_R, PW_V = 20.0, 0.30, 25.0
PW_I = 0.5 * PW_M * PW_R**2
PW_W = PW_V / PW_R
PW_L = PW_I * PW_W
PW_RATIO = EAR_L / PW_L
assert (s(PW_I, ".2f"), s(PW_W, ".0f"), s(PW_L, ".0f")) == ("0.90", "83", "75")
assert (s(math.log10(EAR_L), ".2f"), s(math.log10(PW_L), ".2f")) == ("33.77", "1.88")
assert (s(PW_RATIO, ".2g"), round(math.log10(PW_RATIO))) == ("7.8e+31", 32)
# the tides by themselves: 2.3 ms per century; omega = 2 pi/T falls by the share Delta T/T
PW_SHARE = 2.3e-3 / DAY
PW_DL = EAR_L * PW_SHARE      # kg m^2/s lost in one century
PW_TAU = PW_DL / CENTURY
assert (s(PW_SHARE, ".2g"), s(PW_DL, ".2g"), s(CENTURY, ".3g"), s(PW_TAU, ".2g")) == (
    "2.7e-08", "1.6e+26", "3.16e+09", "4.9e+16")
assert s(5.85e33 * 2.7e-8 / 3.16e9, ".2g") == "5e+16"                     # from the printed inputs

# ------------------------------------------------------------------------------------------- exr:amo-lod-years
LOD_CSV = os.path.join(ROOT, "data", "M1", "iers-lod", "extract", "lod_monthly.csv")
_months = {}
with open(LOD_CSV, newline="") as fh:
    for row in csv.DictReader(fh):
        _months.setdefault(int(row["year"]), []).append(float(row["lod_ms"]))
LY_ALL = [(y, sum(v) / len(v)) for y, v in sorted(_months.items()) if len(v) == 12]   # full years only
assert LY_ALL[0][0] == 1962 and LY_ALL[-1][0] == 2025 and len(LY_ALL) == 64
LY_MEAN = dict(LY_ALL)
LY_YEARS = list(range(1965, 2026, 10))
LY_TXT = {y: s(LY_MEAN[y], ".2f") for y in LY_YEARS}
assert LY_TXT == {1965: "2.20", 1975: "2.69", 1985: "1.45", 1995: "2.31", 2005: "0.44", 2015: "1.26",
                  2025: "-0.07"}, LY_TXT
LY_VAL = {y: float(t) for y, t in LY_TXT.items()}         # the printed table; the answers use these
LY_CH = LY_VAL[2025] - LY_VAL[1965]
LY_RATE = LY_CH / 0.60
LY_TIDE = 0.60 * 1.8
assert (s(LY_CH, ".2f"), s(LY_RATE, ".1f"), s(LY_TIDE, ".2f"), s(LY_TIDE, ".1f")) == ("-2.27", "-3.8", "1.08",
                                                                                     "1.1")
LY_STEPS = {(a, a + 10): LY_VAL[a + 10] - LY_VAL[a] for a in LY_YEARS[:-1]}
LY_BIG = min(LY_STEPS, key=LY_STEPS.get)
assert LY_BIG == (1995, 2005) and s(LY_STEPS[LY_BIG], ".2f") == "-1.87"
assert s(LY_STEPS[LY_BIG] / 0.10, ".1f") == "-18.7" and s(18.7 / 1.8, ".0f") == "10"
assert s(LY_STEPS[(1985, 1995)], ".2f") == "0.86" and s(LY_STEPS[(2005, 2015)], ".2f") == "0.82"

# ------------------------------------------------------------------------------------------- exr:amo-mars-areas
MA_R1, MA_R2 = 2.07e11, 2.49e11           # m
MA_V1 = vis_viva_near(MA_R1, MA_R2)
MA_V2 = MA_V1 * MA_R1 / MA_R2
assert (s(MA_V1 / 1e3, ".1f"), s(MA_V2 / 1e3, ".1f")) == ("26.5", "22.0")
assert abs(MA_V1 / 1e3 - 26.50) < 0.1 and abs(MA_V2 / 1e3 - 21.97) < 0.1      # the fact sheet
assert s(26.5 * 207 / 249, ".1f") == "22.0"                                  # from the printed inputs
MA_A1 = 0.5 * MA_R1 * MA_V1 * DAY
MA_A2 = 0.5 * MA_R2 * MA_V2 * DAY
assert (s(MA_A1, ".3g"), s(MA_A2, ".3g")) == ("2.37e+20", "2.37e+20") and abs(MA_A1 - MA_A2) < 1e6
assert (s(0.5 * 2.07e11 * 26.5e3 * DAY, ".3g"), s(0.5 * 2.49e11 * 22.0e3 * DAY, ".3g")) == ("2.37e+20", "2.37e+20")
MA_TH1 = MA_V1 * DAY / MA_R1              # rad turned in one day, seen from the Sun
MA_TH2 = MA_V2 * DAY / MA_R2
assert (s(MA_TH1, ".4f"), s(MA_TH2, ".5f"), s(MA_TH1 / MA_TH2, ".2f")) == ("0.0110", "0.00763", "1.45")
assert s((MA_R2 / MA_R1)**2, ".2f") == "1.45"
assert (s(26.5e3 * DAY / 2.07e11, ".4f"), s(22.0e3 * DAY / 2.49e11, ".5f")) == ("0.0111", "0.00763")
assert s(0.0111 / 0.00763, ".2f") == "1.45" and s((249 / 207)**2, ".2f") == "1.45"
MA_E = (MA_R2 - MA_R1) / (MA_R2 + MA_R1)
MA_FIG_DAYS = 40                          # the figure draws the triangles of 40 days, so that they show
assert s(MA_E, ".3f") == "0.092"

# the solutions, from the printed inputs
assert s(322.6**2 / (2 * 268.8), ".0f") == "194" and s(0.192 / 0.48, ".2f") == "0.40"
assert s(1000 / 2.3, ".0f") == "435" and s(365 * 3.1, ".0f") == "1132"
assert s(0.90 * 83, ".0f") == "75" and s(5.85e33 / 75, ".2g") == "7.8e+31"
assert (s(2.7e-8 * 5.85e33, ".2g"), s(1.6e26 / 3.16e9, ".1g")) == ("1.6e+26", "5e+16")
assert s(100 * 365.25 * 86400, ".3g") == "3.16e+09"
assert (s(26.5e3 * DAY, ".3g"), s(22.0e3 * DAY, ".3g")) == ("2.29e+09", "1.9e+09")
assert (s(0.5 * 2.07e11 * 2.29e9, ".3g"), s(0.5 * 2.49e11 * 1.90e9, ".3g")) == ("2.37e+20", "2.37e+20")
assert (s(2.29e9 / 2.07e11, ".4f"), s(1.90e9 / 2.49e11, ".5f")) == ("0.0111", "0.00763")
assert s(-1.87 / 0.10, ".1f") == "-18.7" and s(math.sqrt(60**2 + 8.0**2), ".1f") == "60.5"

if __name__ == "__main__":
    print("car", CAR_P, CAR_L, CAR_R60)
    print("grinder", GR_I, GR_L, GR_T, GR_TSTOP)
    print("merry-go-round", MG_I1, MG_I2, MG_W2, MG_K1, MG_K2)
    print("clay ring", CR_W2, CR_K1, CR_K2, CR_LOSS)
    print("one second", OS_C18, OS_C23, OS_LAG)
    print("powers", PW_L, PW_RATIO, PW_DL, PW_TAU)
    print("lod years", LY_TXT, LY_CH, LY_RATE, LY_STEPS)
    print("mars", MA_V1, MA_V2, MA_A1, MA_A2, MA_TH1, MA_TH2, MA_E)

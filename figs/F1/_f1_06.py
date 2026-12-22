"""F1, Chapter 6: the shared numbers, data and fits of the figures of similarity and models.

The properties of air and water are those of Chapter 5 (_f1_05). The world best times of rowing come from
data/F1/rowing-times. The friction line of towing tanks is the ITTC 1957 line. The readings of the lab are simulated
from the motion of a body with a drag proportional to the square of its speed, as the text says, and their fit by
least squares on log-log axes is computed here, with asserts against the numbers of the text.
"""

from __future__ import annotations

import csv
import math
import os

from _f1_04 import G_N, fit, laplace
from _f1_05 import ETA_AIR, NU_AIR, NU_W, RHO_AIR

HERE = os.path.dirname(os.path.abspath(__file__))

G_MOON, G_MARS = 1.62, 3.71                        # m/s^2
NU_SEA = 1.19e-6                                   # m^2/s, sea water at 15 degrees C
C_SOUND = laplace(20)                              # m/s, dry air at 20 degrees C
assert abs(C_SOUND - 343.2) < 0.05 and abs(NU_W - 1.004e-6) < 5e-10 and abs(NU_AIR - 1.503e-5) < 5e-9

# ------------------------------------------------------------------------------------------ similar fans
FAN_D, FAN_N, FAN_Q, FAN_P = 0.30, 20.0, 0.50, 40.0         # m, rev/s, m^3/s, W
FAN2_D, FAN2_N = 0.60, 15.0
FAN2_Q = FAN_Q * (FAN2_N / FAN_N) * (FAN2_D / FAN_D) ** 3
FAN2_P = FAN_P * (FAN2_N / FAN_N) ** 3 * (FAN2_D / FAN_D) ** 5
assert abs(FAN2_Q - 3.0) < 1e-9 and abs(FAN2_P - 540) < 1e-9
assert abs(FAN_Q / (FAN_N * FAN_D**3) - 0.926) < 5e-4


# ------------------------------------------------------------------------------------------ the Reynolds number
def reynolds(v: float, L: float, nu: float) -> float:
    return v * L / nu


# (name, L in m, v in m/s, nu in m^2/s): the ladder of fig:smy-re-ladder
LADDER = [("bacterium", 2e-6, 3e-5, NU_W), ("fly", 5e-3, 2.0, NU_AIR), ("paper case", 0.07, 1.0, NU_AIR),
          ("ball", 0.10, 15.0, NU_AIR), ("swimmer", 1.8, 1.5, NU_W), ("car", 4.5, 30.0, NU_AIR),
          ("whale", 25.0, 5.0, NU_SEA), ("ship", 300.0, 12.0, NU_SEA)]
RE_LADDER = {n: reynolds(v, L, nu) for n, L, v, nu in LADDER}
assert abs(RE_LADDER["bacterium"] - 5.98e-5) < 5e-8 and abs(RE_LADDER["swimmer"] - 2.69e6) < 5e3
assert abs(RE_LADDER["car"] - 8.98e6) < 5e3 and abs(RE_LADDER["ship"] - 3.03e9) < 5e6

# a light aircraft at 50 m/s and its model 1:5 at the same Re in the same air
PLANE_V, PLANE_LAM = 50.0, 5.0
PLANE_VM = PLANE_V * PLANE_LAM
assert PLANE_VM == 250 and abs(PLANE_VM / C_SOUND - 0.73) < 5e-3

# ------------------------------------------------------------------------------------------ the Froude number
def froude(v: float, L: float, g: float = G_N) -> float:
    return v * v / (g * L)


def hull_speed(L: float) -> float:
    """The speed at which the wave of the bow has the length L of the hull, sqrt(g L / (2 pi))."""
    return math.sqrt(G_N * L / (2 * math.pi))


KNOT = 1852 / 3600
assert abs(hull_speed(300) - 21.6) < 0.05 and abs(hull_speed(300) / KNOT - 42.1) < 0.05
assert abs(1 / (2 * math.pi) - 0.159) < 5e-4 and abs(math.sqrt(1 / (2 * math.pi)) - 0.399) < 5e-4
assert abs(froude(12, 300) - 0.0489) < 5e-5


def walk_run(L: float, g: float = G_N, fr: float = 0.5) -> float:
    """The speed of the change from a walk to a run at the Froude number fr."""
    return math.sqrt(fr * g * L)


# Kram, Domingo and Ferris (1997), Table 1: (gravity as a fraction of 9.81 m/s^2, transition speed in m/s, Fr),
# nine subjects with the mean leg length 0.89 m; De Witt et al. (2014): lunar gravity, eight subjects, leg 0.91 m
G_KRAM, LEG_KRAM = 9.81, 0.89
KRAM = [(1.0, 1.98, 0.45), (0.8, 1.84, 0.49), (0.6, 1.65, 0.53), (0.5, 1.55, 0.56), (0.4, 1.39, 0.56),
        (0.2, 1.18, 0.83), (0.1, 0.97, 1.13)]
for _f, _v, _fr in KRAM:          # the paper's Fr is a mean over the subjects, so the mean speed gives it to 0.06
    assert abs(froude(_v, LEG_KRAM, _f * G_KRAM) - _fr) < 0.06
DEWITT_V, DEWITT_SD, DEWITT_FR, LEG_DEWITT = 1.42, 0.24, 1.39, 0.91
assert abs(froude(DEWITT_V, LEG_DEWITT, G_MOON) - 1.37) < 0.005       # 1.39 in the paper, from each subject
assert abs(walk_run(LEG_KRAM) - 2.09) < 5e-3 and abs(walk_run(LEG_KRAM, G_MOON) - 0.849) < 5e-4
assert abs(walk_run(LEG_KRAM, G_MOON, 1.0) - 1.20) < 5e-3
assert abs(DEWITT_V / walk_run(LEG_KRAM, G_MOON) - 1.67) < 5e-3


# ------------------------------------------------------------------------------------------ the model of a ship
SHIP_L, SHIP_V, LAM = 300.0, 12.0, 50.0
MODEL_L, MODEL_V = SHIP_L / LAM, SHIP_V / math.sqrt(LAM)
RE_SHIP, RE_MODEL = reynolds(SHIP_V, SHIP_L, NU_SEA), reynolds(MODEL_V, MODEL_L, NU_W)
V_SAME_RE = SHIP_V * LAM * NU_W / NU_SEA                   # the speed of the model for the same Re
NU_BOTH = NU_SEA / LAM**1.5                                # the fluid that would match both groups
assert MODEL_L == 6.0 and abs(MODEL_V - 1.697) < 5e-4 and abs(RE_SHIP - 3.03e9) < 5e6
assert abs(RE_MODEL - 1.01e7) < 5e4 and abs(RE_SHIP / RE_MODEL - 298) < 0.5 and abs(V_SAME_RE - 506) < 0.5
assert abs(LAM**1.5 - 354) < 0.5 and abs(NU_BOTH - 3.37e-9) < 5e-12


def cf_ittc(re: float) -> float:
    """The friction coefficient of the ITTC 1957 line, 0.075 / (log10 Re - 2)^2."""
    return 0.075 / (math.log10(re) - 2) ** 2


assert abs(cf_ittc(RE_MODEL) - 0.00299) < 5e-6 and abs(cf_ittc(RE_SHIP) - 0.00134) < 5e-6

# Froude's method for the ship: wetted area 12 500 m^2, the model's measured drag 29.0 N in fresh water at 20 C
S_SHIP, F_MODEL, RHO_FRESH, RHO_SEA = 12500.0, 29.0, 998.0, 1025.0
S_MODEL = S_SHIP / LAM**2
CT_MODEL = F_MODEL / (0.5 * RHO_FRESH * MODEL_V**2 * S_MODEL)
C_R = CT_MODEL - cf_ittc(RE_MODEL)
CT_SHIP = cf_ittc(RE_SHIP) + C_R
F_SHIP = CT_SHIP * 0.5 * RHO_SEA * SHIP_V**2 * S_SHIP
F_NAIVE = F_MODEL * (RHO_SEA / RHO_FRESH) * LAM**3              # all of the drag scaled as if it were C_R
assert S_MODEL == 5.0 and abs(CT_MODEL - 0.00404) < 5e-6 and abs(C_R - 0.00104) < 5e-6
assert abs(CT_SHIP - 0.00238) < 5e-6 and abs(F_SHIP - 2.20e6) < 5e3 and abs(F_SHIP * SHIP_V - 26.4e6) < 5e4
assert abs(F_NAIVE - 3.72e6) < 5e3 and abs(F_NAIVE / F_SHIP - 1.69) < 5e-3
assert abs(1.526e-3 / 13534 - 1.1e-7) < 5e-9 and abs(cf_ittc(1e8) - 0.00208) < 5e-6


# ------------------------------------------------------------------------------------------ rowing, McMahon (1971)
ROWING_CSV = os.path.join(HERE, "..", "..", "data", "F1", "rowing-times", "extract", "times.csv")


def rowing(sex: str, oars: int = 1):
    """(rowers, speed in m/s) of the world bests of one sex: the single scull and the sweep boats (oars=1), or the
    single, double and quad sculls (oars=2)."""
    rows = list(csv.DictReader(open(ROWING_CSV)))
    out = [(int(r["rowers"]), 2000 / float(r["time_s"])) for r in rows
           if r["class"][0] == sex and (r["oars_per_rower"] == str(oars) or r["rowers"] == "1")]
    return sorted(out)


ROW_M, ROW_W = rowing("M"), rowing("W")
ROW_FIT_M = fit([math.log10(n) for n, _ in ROW_M], [math.log10(v) for _, v in ROW_M])
ROW_FIT_W = fit([math.log10(n) for n, _ in ROW_W], [math.log10(v) for _, v in ROW_W])
assert [n for n, _ in ROW_M] == [1, 2, 4, 8] and abs(ROW_M[0][1] - 5.118) < 5e-4 and abs(ROW_M[-1][1] - 6.294) < 5e-4
assert abs(ROW_FIT_M[0] - 0.102) < 5e-4 and abs(ROW_FIT_M[1] - 0.0055) < 5e-5
assert abs(ROW_FIT_W[0] - 0.098) < 5e-4 and abs(ROW_FIT_W[1] - 0.0097) < 5e-5
ROW_T8 = 2000 / ROW_M[0][1] / 8 ** (1 / 9)                       # the eight predicted from the single, in s
assert abs(ROW_T8 - 310.1) < 0.05 and abs(2000 / ROW_M[-1][1] / ROW_T8 - 1.025) < 5e-4
assert abs((1 / 9 - ROW_FIT_M[0]) / ROW_FIT_M[1] - 1.65) < 5e-3
assert abs((1 / 9 - ROW_FIT_W[0]) / ROW_FIT_W[1] - 1.31) < 5e-3
assert abs(ROW_M[-1][1] / ROW_M[0][1] - 1.23) < 5e-3
assert abs(8 ** (1 / 9) - 1.26) < 5e-3 and abs(8 ** (1 / 7) - 1.35) < 5e-3

# ------------------------------------------------------------------------------------------ the lab: paper cases
# SIMULATED readings: quadratic drag with v_t = 1.05 m/s for one case and v_t = 1.05 sqrt(n) m/s for n cases,
# dropped from 2.0 m; the time of the last metre with a scatter of 2.5 percent, read from a video at 240 frames
# per second. They stand in for the readings a reader takes.
LAB_VT1, LAB_H = 1.05, 2.0
LAB_T = {1: [0.963, 0.908, 0.933, 0.954, 0.988], 2: [0.675, 0.646, 0.679, 0.654, 0.696],
         4: [0.475, 0.500, 0.475, 0.467, 0.458], 6: [0.388, 0.396, 0.404, 0.396, 0.383],
         9: [0.333, 0.317, 0.333, 0.321, 0.342]}


def fall_time(y: float, vt: float, g: float = G_N) -> float:
    """The time to fall y from rest with quadratic drag and terminal speed vt: (vt/g) arccosh(exp(g y / vt^2))."""
    return vt / g * math.acosh(math.exp(g * y / vt**2))


def lab_point(n: int):
    """(mean speed over the last metre, its standard uncertainty) for a stack of n cases."""
    ts = LAB_T[n]
    m = sum(ts) / len(ts)
    sd = math.sqrt(sum((t - m) ** 2 for t in ts) / (len(ts) - 1))
    return 1.0 / m, sd / m**2 / math.sqrt(len(ts))


LAB_NS = sorted(LAB_T)
LAB_PTS = [(n, *lab_point(n)) for n in LAB_NS]
LAB_FIT = fit([math.log10(n) for n in LAB_NS], [math.log10(v) for _, v, _ in LAB_PTS])
LAB_FIT4 = fit([math.log10(n) for n in LAB_NS[:3]], [math.log10(v) for _, v, _ in LAB_PTS[:3]])
LAB_LAST9 = 1.0 / (fall_time(2.0, 3 * LAB_VT1) - fall_time(1.0, 3 * LAB_VT1)) / (3 * LAB_VT1)
LAB_AT1M9 = math.sqrt(1 - math.exp(-2 * G_N * 1.0 / (3 * LAB_VT1) ** 2))
assert abs(LAB_PTS[0][1] - 1.054) < 5e-4 and abs(LAB_PTS[-1][1] - 3.04) < 5e-3
assert abs(LAB_FIT[0] - 0.484) < 5e-4 and abs(LAB_FIT[1] - 0.007) < 5e-4
assert abs(LAB_FIT4[0] - 0.50) < 5e-3 and abs(LAB_LAST9 - 0.969) < 5e-4 and abs(LAB_AT1M9 - 0.928) < 5e-4
assert abs(math.sqrt(1 - math.exp(-2 * G_N * 0.2 / 1.0)) - 0.99) < 5e-3 and abs(1.0 / (2 * G_N) - 0.05) < 5e-3
assert abs((3 * LAB_VT1) ** 2 / (2 * G_N) - 0.51) < 5e-3 and abs(reynolds(1.0, 0.07, NU_AIR) - 4.7e3) < 50
assert all(1.0 / (fall_time(2.0, LAB_VT1 * math.sqrt(n)) - fall_time(1.0, LAB_VT1 * math.sqrt(n)))
           / (LAB_VT1 * math.sqrt(n)) > 0.998 for n in (1, 2, 4))
assert abs((0.5 - LAB_FIT[0]) / LAB_FIT[1] - 2.3) < 0.05
assert abs(RE_LADDER['ball'] / RE_LADDER['fly'] - 150) < 0.5
assert abs(RE_LADDER['swimmer'] / RE_LADDER['car'] - 0.30) < 5e-3

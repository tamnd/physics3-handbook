"""F1, Chapter 7: the shared numbers, data and fits of the figures of scaling laws.

The world records of weightlifting come from data/F1/iwf-records. The values of the person, the bones, the potato and
the ruler are round inputs that the text states. The readings of the lab are simulated from the first mode of a
cantilever with an effective length a little longer than the free length, as the text says, and their fit by least
squares on log-log axes is computed here, with asserts against the numbers of the text.
"""

from __future__ import annotations

import csv
import math
import os

from _f1_04 import G_N, fit

HERE = os.path.dirname(os.path.abspath(__file__))

# ------------------------------------------------------------------------------------------ the square-cube law
CUBES = [(s, 6 * s * s, s**3, 6 / s) for s in (1, 2, 3)]          # side, area, volume, area over volume
ICE_BIG, ICE_SMALL, ICE_N = 0.10, 0.01, 1000                     # m, m, number of small cubes
ICE_A_BIG, ICE_A_SMALL = 6 * ICE_BIG**2, ICE_N * 6 * ICE_SMALL**2  # m^2


def exponent(y1: float, y2: float, l1: float, l2: float) -> float:
    """The scaling exponent from two points: log(y2/y1) / log(l2/l1)."""
    return math.log(y2 / y1) / math.log(l2 / l1)


# (name, size in m) of the marks of fig:scl-sv: the sizes of fig:smy-re-ladder of Chapter 6
SV_MARKS = [("bacterium", 2e-6), ("fly", 5e-3), ("swimmer", 1.8), ("whale", 25.0)]

# ------------------------------------------------------------------------------------------ strength and size
PERSON_H, PERSON_M, FEMUR_A = 1.75, 70.0, 4.0e-4                 # m, kg, m^2 (the bone wall of the shaft)
SIGMA_STAND = PERSON_M * G_N / FEMUR_A                           # Pa, standing on one leg
GIANT = 10.0
SIGMA_GIANT = SIGMA_STAND * GIANT
SAFETY = (2.0, 4.0)                                              # Biewener (1989), strenuous activity
LAM_FAIL = SAFETY                                                # the factor of size that brings the safety to 1
GALILEO_BONE = 3 ** 1.5                                          # the thickness of a bone 3 times longer
GRANITE_SIGMA, GRANITE_RHO = 200e6, 2700.0                       # Pa, kg/m^3
H_GRANITE = GRANITE_SIGMA / (GRANITE_RHO * G_N)
WOOD_SIGMA, WOOD_RHO = 40e6, 500.0
H_WOOD = WOOD_SIGMA / (WOOD_RHO * G_N)
TREE_TALL, TREE_MAX = 112.7, (122.0, 130.0)                      # m, Koch et al. (2004)

# ------------------------------------------------------------------------------------------ the records of lifting
IWF_CSV = os.path.join(HERE, "..", "..", "data", "F1", "iwf-records", "extract", "totals.csv")


def records(sex: str, kind: str = "record"):
    """(upper limit of body mass in kg, total in kg) of the categories of one sex with a limit, lifted records only
    unless kind is None, and (lower limit) as a third item: the limit of the category below, or None."""
    rows = [r for r in csv.DictReader(open(IWF_CSV)) if r["sex"] == sex and r["limit_kg"]]
    out, below = [], None
    for r in rows:
        m = float(r["limit_kg"])
        if kind is None or r["kind"] == kind:
            out.append((m, float(r["total_kg"]), below))
        below = m
    return out


REC_M, REC_W = records("M"), records("W")
REC_W_ALL = records("W", None)


def logfit(pts):
    return fit([math.log10(m) for m, _, _ in pts], [math.log10(t) for _, t, _ in pts])


FIT_M, FIT_W = logfit(REC_M), logfit(REC_W)
PRED_102 = 318 * (102 / 61) ** (2 / 3)          # men 102 kg from men 61 kg by the 2/3 law
FIT_102 = 10 ** FIT_M[2] * 102 ** FIT_M[0]

# ------------------------------------------------------------------------------------------ heat
MOUSE_M = 0.020
L_RATIO_MOUSE = (PERSON_M / MOUSE_M) ** (1 / 3)
KAPPA_POTATO = 1.4e-7                                            # m^2/s
FO_90 = math.log(20) / math.pi**2                                # the centre of a sphere at 0.9 of the step


def centre(fo: float, n: int = 60) -> float:
    """The fraction of the step that the centre of a sphere still lacks at the Fourier number fo (surface held)."""
    if fo <= 0:
        return 1.0
    return 2 * sum((-1) ** (k + 1) * math.exp(-(k * math.pi) ** 2 * fo) for k in range(1, n + 1))


POT_R = 0.025
T_POT = FO_90 * POT_R**2 / KAPPA_POTATO / 60                     # min
T_POT2 = FO_90 * (2 * POT_R) ** 2 / KAPPA_POTATO / 60

# ------------------------------------------------------------------------------------------ jumping
V_FLEA, H_FLEA_SEEN = 1.0, 0.035                                 # Bennet-Clark and Alder (1967)
V_LOCUST = 3.2                                                   # Bennet-Clark (1975)
H_PERSON = 0.50                                                  # m, a good standing jump, an input
H_FLEA, H_LOCUST = V_FLEA**2 / (2 * G_N), V_LOCUST**2 / (2 * G_N)
V_PERSON = math.sqrt(2 * G_N * H_PERSON)
W_MUSCLE, F_MUSCLE = 50.0, 0.10                                  # J per kg of muscle, the part of the mass
H_MUSCLE = W_MUSCLE * F_MUSCLE / G_N
D_PERSON, D_FLEA = 0.40, 0.40e-3                                 # m, the push of the legs (inputs)
T_PUSH_PERSON = 2 * D_PERSON / V_PERSON
T_PUSH_FLEA = 2 * D_FLEA / V_FLEA

# ------------------------------------------------------------------------------------------ frequency and size
VIOLIN_L, CELLO_L = 0.33, 0.69                                   # m, the vibrating length of the strings
BEAM_K = 1.8751040687 ** 2 / (2 * math.pi) / math.sqrt(12)       # f = K (t/L^2) sqrt(E/rho) for a cantilever
STEEL_E, STEEL_RHO = 200e9, 7900.0
RULER_T = 0.80e-3
RULER_C = BEAM_K * RULER_T * math.sqrt(STEEL_E / STEEL_RHO)      # m^2/s, f = C / L^2


def ruler_f(L: float, delta: float = 0.0) -> float:
    return RULER_C / (L + delta) ** 2


# SIMULATED readings: the first mode of the ruler of RULER_C with the effective length L + 4 mm (the edge of the table
# and the book are not a rigid clamp), five plucks at each free length, with a scatter of 1 percent, read to 0.1 Hz.
LAB_DELTA = 0.004
LAB_F = {0.05: [221.3, 218.9, 224.0, 220.2, 222.6], 0.06: [158.4, 157.0, 160.1, 156.2, 158.9],
         0.07: [118.0, 119.6, 117.2, 118.9, 120.1], 0.08: [91.8, 92.9, 91.1, 93.4, 92.0],
         0.10: [60.4, 59.6, 61.0, 60.0, 59.3]}


def lab_point(L: float):
    fs = LAB_F[L]
    m = sum(fs) / len(fs)
    sd = math.sqrt(sum((f - m) ** 2 for f in fs) / (len(fs) - 1))
    return m, sd / math.sqrt(len(fs))


LAB_LS = sorted(LAB_F)
LAB_PTS = [(L, *lab_point(L)) for L in LAB_LS]
LAB_FIT = fit([math.log10(L) for L in LAB_LS], [math.log10(f) for _, f, _ in LAB_PTS])
# The test of the condition: 1/sqrt(f) = (L + delta)/sqrt(C) is a line in L. Its intercept over its slope is delta,
# with the covariance of the two in the uncertainty (they are correlated, since the mean of L is not zero).
_XS = LAB_LS
_YS = [f ** -0.5 for _, f, _ in LAB_PTS]
INV_B, INV_SB, INV_A, INV_SA = fit(_XS, _YS)
_MX = sum(_XS) / len(_XS)
INV_COV = -_MX * INV_SB**2                                         # cov(a, b) of a fit by least squares
DELTA_FIT = INV_A / INV_B
DELTA_SD = math.sqrt((INV_SA / INV_B) ** 2 + (INV_A * INV_SB / INV_B**2) ** 2
                     - 2 * (1 / INV_B) * (INV_A / INV_B**2) * INV_COV)
DELTA_SD_NOCOV = math.sqrt((INV_SA / INV_B) ** 2 + (INV_A * INV_SB / INV_B**2) ** 2)
C_FIT = 1 / INV_B**2                                               # m^2/s
T_FIT = C_FIT / (BEAM_K * math.sqrt(STEEL_E / STEEL_RHO))          # m, the thickness that C gives
LAB_FIT_D = fit([math.log10(L + DELTA_FIT) for L in LAB_LS], [math.log10(f) for _, f, _ in LAB_PTS])
PRED_15 = (ruler_f(0.15), C_FIT / (0.15 + DELTA_FIT) ** 2, 10 ** LAB_FIT[2] * 0.15 ** LAB_FIT[0])

assert abs(SIGMA_STAND / 1e6 - 1.716) < 1e-3 and abs(GALILEO_BONE - 5.196) < 1e-3
assert round(H_GRANITE) == 7553 and round(H_WOOD) == 8158
assert abs(FIT_M[0] - 0.558) < 5e-4 and abs(FIT_M[1] - 0.035) < 5e-4
assert abs(FIT_W[0] - 0.588) < 5e-4 and abs(FIT_W[1] - 0.050) < 5e-4
assert round(PRED_102) == 448 and round(FIT_102) == 426
assert abs(L_RATIO_MOUSE - 15.2) < 0.05 and abs(T_POT - 22.6) < 0.05 and abs(T_POT2 - 90.3) < 0.05
assert abs(H_LOCUST - 0.52) < 5e-3 and abs(V_PERSON - 3.1) < 0.05 and abs(H_MUSCLE - 0.51) < 5e-3
assert abs(T_PUSH_PERSON - 0.26) < 5e-3 and abs(T_PUSH_FLEA - 0.8e-3) < 1e-9
assert abs(LAB_FIT[0] + 1.881) < 5e-4 and abs(LAB_FIT[1] - 0.011) < 5e-4 and round((LAB_FIT[0] + 2) / LAB_FIT[1]) == 11
assert abs(DELTA_FIT - 4.3e-3) < 5e-5 and abs(DELTA_SD - 0.2e-3) < 5e-5
assert abs(LAB_FIT_D[0] + 1.998) < 5e-4 and abs(LAB_FIT_D[1] - 0.004) < 5e-4
assert abs(T_FIT - 0.805e-3) < 5e-7

if __name__ == "__main__":
    print("cubes", CUBES, "ice", ICE_A_BIG, ICE_A_SMALL)
    print("sigma stand MPa", SIGMA_STAND / 1e6, "giant", SIGMA_GIANT / 1e6, "galileo", GALILEO_BONE, GALILEO_BONE / 3)
    print("h granite", H_GRANITE, "h wood", H_WOOD)
    print("men", REC_M, "\nfit", FIT_M, "\nwomen", REC_W, "\nfit", FIT_W)
    print("pred102", PRED_102, "fit102", FIT_102, (2/3 - FIT_M[0]) / FIT_M[1], (2/3 - FIT_W[0]) / FIT_W[1])
    print("mouse", L_RATIO_MOUSE, "FO", FO_90, centre(FO_90), "pot", T_POT, T_POT2)
    print("flea h", H_FLEA, "locust", H_LOCUST, "vperson", V_PERSON, "hmuscle", H_MUSCLE)
    print("tpush", T_PUSH_PERSON, T_PUSH_FLEA, "beamK", BEAM_K, "C", RULER_C, [ruler_f(L) for L in LAB_LS])
    print("lab", LAB_PTS, "\nfit", LAB_FIT, (LAB_FIT[0] + 2) / LAB_FIT[1])
    print("cello", CELLO_L / VIOLIN_L, "sqrt(E/rho)", math.sqrt(STEEL_E / STEEL_RHO))
    print("inv fit", INV_B, INV_SB, INV_A, INV_SA, "delta", DELTA_FIT, DELTA_SD, "no cov", DELTA_SD_NOCOV)
    print("C", C_FIT, "t", T_FIT, "fitd", LAB_FIT_D, (LAB_FIT_D[0] + 2) / LAB_FIT_D[1], "pred15", PRED_15)

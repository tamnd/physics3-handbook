"""F1, Chapter 5: the shared numbers, data and fits of the figures of the pi theorem.

The radii of the Trinity fireball come from data/F1/taylor-trinity (Table 1 of Taylor 1950). The drag coefficient of
a smooth sphere is the fit of Morrison (2016), as in B1 Chapter 1. The factor of the period of a pendulum at a large
amplitude is the exact one, 2K(k)/pi, from _f1_04. The readings of the lab and of the exercise on a tin are simulated,
as the text says, and their fits by least squares on log-log axes are computed here, with asserts against the numbers
of the text.
"""

from __future__ import annotations

import csv
import math
import os

from _f1_04 import G_N, GS, RHO_W, amp_factor, fit

HERE = os.path.dirname(os.path.abspath(__file__))
TRINITY_CSV = os.path.join(HERE, "..", "..", "data", "F1", "taylor-trinity", "extract", "trinity.csv")

RHO_AIR, ETA_AIR = 1.204, 1.81e-5       # air at 20 degrees C: kg/m^3, Pa s
ETA_W = 1.002e-3                         # water at 20 degrees C, Pa s
KT = 4.184e12                            # J, one kiloton of TNT

# ------------------------------------------------------------------------------------------ the pendulum
PEND = [(1.0, G_N), (0.25, G_N), (1.0, 1.62)]      # (L in m, g in m/s^2): Earth 1 m, Earth 0.25 m, Moon 1 m


def pend_period(L: float, g: float, theta0_deg: float) -> float:
    return 2 * math.pi * math.sqrt(L / g) * amp_factor(theta0_deg)


assert abs(pend_period(1.0, 1.62, 0) - 4.937) < 5e-4 and abs(2 * math.pi * amp_factor(90) - 7.416) < 5e-4


# ------------------------------------------------------------------------------------------ the drag on a sphere
def morrison_cd(re: float) -> float:
    """The drag coefficient of a smooth sphere from the fit of Morrison (2016), for Re up to 1e6."""
    return (24 / re + 2.6 * (re / 5.0) / (1 + (re / 5.0) ** 1.52)
            + 0.411 * (re / 2.63e5) ** -7.94 / (1 + (re / 2.63e5) ** -8.0)
            + 0.25 * (re / 1e6) / (1 + re / 1e6))


assert abs(morrison_cd(1e3) - 0.484) < 5e-4 and abs(morrison_cd(1e4) - 0.393) < 5e-4
assert abs(morrison_cd(1e5) - 0.426) < 5e-4 and abs(morrison_cd(3e5) - 0.173) < 5e-4
NU_AIR, NU_W = ETA_AIR / RHO_AIR, ETA_W / RHO_W
RE_BALL = RHO_AIR * 15 * 0.10 / ETA_AIR            # a ball of 0.10 m at 15 m/s in air
V_WATER = 15 * NU_W / NU_AIR                       # the speed in water for the same Re
assert abs(RE_BALL - 9.98e4) < 50 and abs(V_WATER - 1.00) < 5e-3
assert abs(RHO_W * V_WATER**2 / (RHO_AIR * 15**2) - 3.70) < 5e-3

# ------------------------------------------------------------------------------------------ the Trinity fireball
with open(TRINITY_CSV, encoding="utf-8") as fh:
    TRINITY = [(float(r["t_ms"]) * 1e-3, float(r["r_m"])) for r in csv.DictReader(fh)]
assert len(TRINITY) == 25 and TRINITY[21] == (0.025, 130.0)
FIT_PTS = TRINITY[1:]                              # R from 19.9 m on, the range of Taylor's fit
T_SLOPE, T_ERR, T_ICPT, _ = fit([math.log10(t) for t, _ in FIT_PTS], [math.log10(r) for _, r in FIT_PTS])
A_SLOPE, A_ERR, _, _ = fit([math.log10(t) for t, _ in TRINITY], [math.log10(r) for _, r in TRINITY])
RHO0 = 1.2                                          # kg/m^3, the air near the ground


def energy(t: float, r: float) -> float:
    """The energy in J from one point with the constant 1: rho0 R^5 / t^2."""
    return RHO0 * r**5 / t**2


E_PTS = [energy(t, r) for t, r in TRINITY]
_L = [math.log10(e) for e in E_PTS[1:]]
E_MEAN = 10 ** (sum(_L) / len(_L))                 # the geometric mean of the 24 points
E_SD = math.sqrt(sum((x - math.log10(E_MEAN)) ** 2 for x in _L) / (len(_L) - 1))
E_SEM = E_SD / math.sqrt(len(_L))
E_25 = energy(0.025, 130.0)
TAYLOR_KT, SELBY_KT, SELBY_ERR = 16.8, 24.8, 2.0
assert abs(T_SLOPE - 0.390) < 5e-4 and abs(T_ERR - 0.002) < 5e-4 and abs(A_SLOPE - 0.406) < 5e-4
assert abs(E_MEAN - 8.15e13) < 5e10 and abs(E_MEAN / KT - 19.5) < 0.05 and abs(10**E_SD - 1.12) < 5e-3
assert abs(E_MEAN / KT * math.log(10) * E_SEM - 0.5) < 0.05 and abs(E_25 - 7.13e13) < 5e10 and abs(E_25 / KT - 17.0) < 0.05
assert abs(SELBY_KT / (E_MEAN / KT) - 1.27) < 5e-3 and abs((E_MEAN / KT / SELBY_KT) ** 0.2 - 0.95) < 5e-3
assert abs(energy(1.93e-3, 48.7) / KT - 21.1) < 0.05 and abs(130 * 4**0.4 - 226) < 0.5

# ------------------------------------------------------------------------------------------ the lab, simulated
BOTTLE_D, H1, H2 = 0.088, 0.200, 0.100           # m: the inner diameter, the two marks above the hole


def torricelli(d: float, cc: float) -> float:
    """The time in s for the level to fall from H1 to H2 through a hole of diameter d in m, with the factor cc."""
    return (BOTTLE_D / d) ** 2 * math.sqrt(2 / G_N) * (math.sqrt(H1) - math.sqrt(H2)) / cc


LAB = [(3.0, (80.9, 79.6, 81.8)), (4.0, (47.9, 48.6, 47.3)), (5.0, (29.4, 28.9, 29.8)), (6.0, (21.3, 20.8, 21.1))]
LAB_T = [(d, round(sum(r) / 3, 1)) for d, r in LAB]
D_SLOPE, D_ERR, D_ICPT, D_ICPT_ERR = fit([math.log10(d) for d, _ in LAB_T], [math.log10(t) for _, t in LAB_T])
CC = [torricelli(d * 1e-3, 1.0) / t for d, t in LAB_T]
CC_MEAN = sum(CC) / len(CC)
assert LAB_T == [(3.0, 80.8), (4.0, 47.9), (5.0, 29.4), (6.0, 21.1)]
assert abs(D_SLOPE + 1.96) < 5e-3 and abs(D_ERR - 0.05) < 5e-3 and abs(CC_MEAN - 0.61) < 5e-3

# ------------------------------------------------------------------------------------------ the tin, simulated
TIN = [(0.04, 57.6), (0.08, 83.1), (0.12, 100.2), (0.16, 117.4), (0.20, 129.8)]
H_SLOPE, H_ERR, H_ICPT, _ = fit([math.log10(h) for h, _ in TIN], [math.log10(t) for _, t in TIN])
assert abs(H_SLOPE - 0.505) < 5e-4 and abs(H_ERR - 0.007) < 5e-4

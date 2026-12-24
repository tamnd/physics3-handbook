"""F1, Chapter 12: the shared numbers of the figures of checking answers.

The Mars Climate Orbiter numbers come from the report of the board (mcomib1999, pp. 13-14), the fuel of the Boeing
767 from the report of the board of inquiry (lockwood1985, pp. 41-42), and the neutrino numbers from OPERA
(opera2011, opera2012), Kamiokande II (hirata1987), IAU Circular 4316 (kunkel1987) and the distance of the Large
Magellanic Cloud (pietrzynski2019). The asserts hold the numbers of the text.
"""

from __future__ import annotations

import math

G_N = 9.80665                    # m/s^2, standard gravity
LB = 0.45359237                  # kg in a pound
LBF = LB * G_N                   # N in a pound-force
C = 299792458.0                  # m/s
assert abs(LBF - 4.448) < 0.001

# ------------------------------------------------------------------------------------------ the Mars Climate Orbiter
MCO_PLANNED = 226.0              # km, the first periapsis after TCM-4
MCO_WEEK = (150.0, 170.0)        # km, the range found in the week before the burn
MCO_HOUR = 110.0                 # km, one hour before the burn
MCO_SURVIVE = 80.0               # km, the lowest periapsis the orbiter could survive
MCO_FOUND = 57.0                 # km, the estimate after the loss

# ------------------------------------------------------------------------------------------ the Gimli Glider
LITRES_IN = 7682.0               # L in the tanks by the drip sticks
FACTOR = 1.77                    # lb/L, the factor the crew used
NEED = 22300.0                   # kg, the minimum of the flight plan
ON_BOARD_LB = LITRES_IN * FACTOR                     # 13 597, taken as kg
ADD_LB = NEED - ON_BOARD_LB                          # 8703, taken as kg
ADD_L = ADD_LB / FACTOR                              # 4916 L
LB_PER_KG = 2.2                                      # the round factor of the report
IN_KG = ON_BOARD_LB / LB_PER_KG                      # 6180 kg
ADD_KG = ADD_LB / LB_PER_KG                          # 3956 kg
TRUE_KG = IN_KG + ADD_KG                             # 10 136 kg, the report gives 10 140
assert round(ON_BOARD_LB) == 13597 and round(ADD_LB) == 8703 and abs(ADD_L - 4916) < 1
assert round(IN_KG, -1) == 6180 and abs(TRUE_KG - 10140) < 10

# ------------------------------------------------------------------------------------------ OPERA
L_OPERA = 730534.61              # m, the baseline
T_C = L_OPERA / C                # s, 2.4368 ms
DT_2011 = 60.7e-9                # s, the early arrival of 2011
EPS_2011 = 2.48e-5               # (v - c)/c of the paper of 2011
EPS_2012 = 2.7e-6                # the corrected value of 2012
SIG_2012 = 4.6e-6                # its two uncertainties put together
R_EARTH = 6371.0                 # km
SAG = R_EARTH - math.sqrt(R_EARTH**2 - (L_OPERA / 2e3) ** 2)       # km, the depth at the middle
assert abs(T_C - 2.4368e-3) < 1e-7 and abs(DT_2011 / T_C - 2.49e-5) < 1e-7 and abs(SAG - 10.5) < 0.05

# ------------------------------------------------------------------------------------------ SN 1987A
EPS_SN = 2e-9                    # the bound on |v - c|/c
LY = 162000.0                    # years of travel, from 49.59 kpc
assert abs(3.0 / (LY * 365.25 * 24) - 2e-9) < 0.2e-9


# ------------------------------------------------------------------------------------------ the pendulum
def agm(a: float, b: float) -> float:
    while abs(a - b) > 1e-15:
        a, b = (a + b) / 2, math.sqrt(a * b)
    return a


def period_ratio(theta0_deg: float) -> float:
    """The exact period of a pendulum of amplitude theta0, in units of 2 pi sqrt(L/g): 1/agm(1, cos(theta0/2))."""
    return 1.0 / agm(1.0, math.cos(math.radians(theta0_deg) / 2))


PEND_ANGLES = (10, 30, 45, 60, 90, 120, 150, 170)
assert abs(period_ratio(60) - 1.0732) < 1e-4 and abs(period_ratio(90) - 1.1803) < 1e-4
assert abs(period_ratio(170) - 2.4394) < 1e-3

"""M2, Chapter 2: the simulated readings of lab:dmp-pendulum-decay and the fits of Section 2.6. Not a measurement.

The readings are the files of data/M2/dmp-pendulum-decay/extract/, made by its fetch.py from a model (see its
README.md). The air run has the 101 maxima on the side of the release; the water run the 13 turning points on both
sides. Each flag reading has the error 0.5 mm, so each amplitude of the bottle has SIG = 0.5 L/l_f = 0.83 mm.
"""

from __future__ import annotations

import math
import os

import numpy as np

from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "M2", "dmp-pendulum-decay", "extract")

L, L_FLAG = 1.000, 0.600           # m, the centre of the bottle and the flag below the pivot
M, RHO_V = 0.950, 0.50             # kg, the bottle and the water it displaces (also the added mass of the model)
DIAM, HEIGHT = 0.065, 0.20         # m
S = DIAM * HEIGHT                  # m^2, 0.013
SIG = 0.5 * L / L_FLAG             # mm, the error of one amplitude of the bottle

AIR = ph.read_table(os.path.join(DATA, "air.csv"))
WATER = ph.read_table(os.path.join(DATA, "water.csv"))
N, T_S, A = AIR["n"], AIR["t_s"], AIR["bob_mm"]
NW, TW_S, AW = WATER["n"], WATER["t_s"], WATER["bob_mm"]

T_AIR = (T_S[-1] - T_S[0]) / 100           # s, 2.006
W0 = 2 * math.pi / T_AIR                   # rad/s, 3.132
FIT_AIR = ph.linear_fit(T_S, np.log(A), SIG / A)       # slope -gamma/2
GAMMA = -2 * FIT_AIR.slope
Q_AIR = W0 / GAMMA
RES_AIR = np.log(A) - FIT_AIR(T_S)


def decrement(lo: int, hi: int):
    """The fit of ln A against n over swings lo to hi (both included): the decrement and its standard error."""
    f = ph.linear_fit(N[lo:hi + 1], np.log(A[lo:hi + 1]), SIG / A[lo:hi + 1])
    return -f.slope, f.slope_err, float(A[lo:hi + 1].mean())


HALF1, HALF2 = decrement(0, 50), decrement(50, 100)
BLOCKS = [decrement(k, k + 20) for k in range(0, 100, 20)]      # exr:dmp-lab-mixed

T_WATER = 2 * (TW_S[-1] - TW_S[0]) / 12   # s, 3.617
W_WATER = 2 * math.pi / T_WATER
INV_W = 1000 / AW                          # 1/m
SIG_INV = 1000 * SIG / AW ** 2             # 1/m
FIT_WATER = ph.linear_fit(TW_S, INV_W, SIG_INV)        # slope kappa in 1/(m s)
LN_WATER = ph.linear_fit(TW_S, np.log(AW))              # the straight line of ln A, equal weights
CD_WATER = 3 * math.pi * (M + RHO_V) * FIT_WATER.slope / (4 * W_WATER) / (0.5 * 1000 * S)

# The numbers of the text
assert round(T_AIR, 3) == 2.006 and round(W0, 3) == 3.132
assert round(-FIT_AIR.slope * 1e3, 3) == 2.544 and round(FIT_AIR.slope_err * 1e3, 3) == 0.012
assert round(GAMMA * 1e3, 2) == 5.09 and 610 < Q_AIR < 625 and round(FIT_AIR.chi2) == 180
assert round(HALF1[0], 5) == 0.00548 and round(HALF2[0], 5) == 0.00474
assert round(HALF1[2]) == 131 and round(HALF2[2]) == 102
assert round(T_WATER, 3) == 3.617 and round(W_WATER, 3) == 1.737
assert round(FIT_WATER.slope, 2) == 4.29 and round(FIT_WATER.slope_err, 2) == 0.08 and round(FIT_WATER.chi2) == 12
assert round(CD_WATER, 1) == 1.3

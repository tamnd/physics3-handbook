"""M2, Chapter 8: the simulated readings of lab:stw-string-tube and their fits (Section 8.6). Not a measurement.

Part one: a cord with mu = 24 g / 20.0 m = 1.20 g/m under a bottle of m = 1.046 kg, L = 0.600 m from the loop on the
speaker to the pencil; the frequencies of the modes n = 1 to 6 (model: a cord that stretches 0.2 percent, error 1 Hz).
Part two: a tube of r = 13.0 mm in water; the loud lengths L_j for five tones (model: v = 345.24 m/s from the data
set speed-of-sound-air at 22 C and 50 percent humidity, Delta L = 0.61 r, error 2 mm on each length).
The fits are unweighted (ph.linear_fit without yerr), so the uncertainties come from the scatter.
"""

from __future__ import annotations

import math
import os

import numpy as np

from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "M2", "speed-of-sound-air", "extract")
SPEED = ph.read_table(os.path.join(DATA, "speed.csv"))

# Part one
L = 0.600                      # m
MU = 24e-3 / 20.0              # kg/m
M_BOTTLE = 1.046               # kg
G = 9.81
N = np.arange(1, 7)
F_N = np.array([79, 151, 232, 308, 384, 464], float)        # Hz
FIT_STRING = ph.linear_fit(N, F_N)
F_T = M_BOTTLE * G
V_SCALE = math.sqrt(round(F_T, 2) / MU)
V_LOOPS = 2 * L * round(FIT_STRING.slope, 2)

# The exercise exr:stw-lab-loop-count: the mode n = 1 missed, the others numbered from 1
N_WRONG = np.arange(1, 6)
F_WRONG = np.array([154, 231, 309, 386, 463], float)
FIT_WRONG = ph.linear_fit(N_WRONG, F_WRONG)

# Part two
R = 13.0                       # mm
TONES = [1000, 1200, 1400, 1600, 1800]
LENGTHS = {1000: [76, 253], 1200: [64, 206], 1400: [55, 176], 1600: [45, 156, 262], 1800: [42, 136, 232]}   # mm
T_J = np.array([(2 * j - 1) / (4 * f) * 1e3 for f in TONES for j in range(1, len(LENGTHS[f]) + 1)])          # ms
L_J = np.array([x for f in TONES for x in LENGTHS[f]], float)                                                # mm
FIT_TUBE = ph.linear_fit(T_J, L_J)            # slope in mm/ms = m/s, intercept -Delta L in mm
V_TUBE, DV_TUBE = FIT_TUBE.slope, FIT_TUBE.slope_err
DL_TUBE, DDL_TUBE = -FIT_TUBE.intercept, FIT_TUBE.intercept_err
RES_TUBE = L_J - FIT_TUBE(T_J)
V_PAIR = np.array([2 * f * (LENGTHS[f][1] - LENGTHS[f][0]) / 1000 for f in TONES])                         # m/s
DV_PAIR = np.array([2 * f * 2 * math.sqrt(2) / 1000 for f in TONES])                                         # m/s

# The numbers of the text
assert round(F_T, 2) == 10.26 and round(V_SCALE, 2) == 92.47
assert round(FIT_STRING.slope, 2) == 77.14 and round(FIT_STRING.slope_err, 2) == 0.51
assert round(FIT_STRING.intercept, 1) == -0.3 and round(FIT_STRING.intercept_err, 1) == 2.0
assert round(V_LOOPS, 2) == 92.57
assert round(FIT_WRONG.slope, 2) == 77.30 and round(FIT_WRONG.intercept, 1) == 76.7
assert len(T_J) == 12 and round(V_TUBE, 1) == 345.5 and round(DV_TUBE, 1) == 2.0
assert round(DL_TUBE, 1) == 7.9 and round(DDL_TUBE, 1) == 1.0
assert list(np.round(V_PAIR, 1)) == [354.0, 340.8, 338.8, 355.2, 338.4]
assert round(V_PAIR.mean(), 1) == 345.4 and round(V_PAIR.std(ddof=1) / math.sqrt(5), 1) == 3.8
_i22 = int(np.where(SPEED["t_C"] == 22)[0][0])
assert (SPEED["c_dry"][_i22], SPEED["c_rh50"][_i22], SPEED["c_rh100"][_i22]) == (344.52, 345.24, 345.95)

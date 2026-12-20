"""M2, Chapter 5: the simulated readings of lab:chn-beaded-string and the analysis of Section 5.6. Not a measurement.

The readings are the files of data/M2/chn-beaded-string/extract/, made by its fetch.py from the model of the lab (see
its README.md): calibration.csv (the bag mass M and the length l between the end marks), sag.csv (the sag s of the
middle bead), modes.csv (the time t10 of 10 swings of each mode) and shapes.csv (the displacements of the five beads
in the frame of the largest swing).

The analysis, as in the section: a least-squares line l = l0 + Mg/k_b; the sag gives theta = s/(4.5 a) and the extra
length Delta L = 8.75 a theta^2 (eq:chn-lab-sag), so F_T = k_b (D + Delta L - l0); kappa = F_T/a,
omega0 = sqrt(kappa/m) and the model f_n = (omega0/pi) sin(n pi/12) (eq:chn-omega-n, N = 5), with the uncertainty
0.32 percent from F_T and m; the measured f_n = 10/t10 with the error 0.006 s of t10; and the amplitude A of each
shape from the least-squares fit of A sin(j n pi/6).
"""

from __future__ import annotations

import math
import os

import numpy as np

from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "M2", "chn-beaded-string", "extract")

G, D, A, N = 9.81, 1.200, 0.200, 5       # m/s^2, m, m, beads
M_BEADS = 0.103                          # kg, the five beads together
M = M_BEADS / N                          # kg, one bead
DT10, DY = 0.006, 0.7                    # s and mm: the errors of the readings
REL_MODEL = 0.0032                       # the relative uncertainty of the model frequencies, from F_T and m

CAL = ph.read_table(os.path.join(DATA, "calibration.csv"))
SAG = float(ph.read_table(os.path.join(DATA, "sag.csv"))["s_m"][0])
MODES = ph.read_table(os.path.join(DATA, "modes.csv"))
SHAPES = ph.read_table(os.path.join(DATA, "shapes.csv"))

WEIGHT = CAL["M_kg"] * G                 # N
LENGTH = CAL["l_m"]                      # m
FIT = ph.linear_fit(WEIGHT, LENGTH)      # l = l0 + Mg/k_b
KB = 1 / FIT.slope                       # N/m
L0 = FIT.intercept                       # m
THETA = SAG / (4.5 * A)
DL = 8.75 * A * THETA ** 2               # m
FT = KB * (D + DL - L0)                  # N
OMEGA0 = math.sqrt(FT / A / M)           # rad/s
NS = np.arange(1, N + 1)
KN = NS * math.pi / D                    # rad/m
T10 = MODES["t10_s"]
F_MEAS = 10 / T10                        # Hz
DF_MEAS = F_MEAS * DT10 / T10
F_MODEL = OMEGA0 / math.pi * np.sin(NS * math.pi / 12)
DF_MODEL = REL_MODEL * F_MODEL
V_STRING = math.sqrt(FT / (M_BEADS / D))  # m/s, the smooth string of the same mass per length


def shape(n: int) -> np.ndarray:
    """The displacements y1 to y5 (mm) of the beads in mode n."""
    return np.array([SHAPES[f"y{j}_mm"][n - 1] for j in range(1, N + 1)])


def amplitude(n: int) -> float:
    """The least-squares A (mm) of A sin(j n pi/6) through the five displacements of mode n."""
    u = np.sin(NS * n * math.pi / 6)
    return float(u @ shape(n) / (u @ u))

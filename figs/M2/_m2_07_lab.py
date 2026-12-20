"""M2, Chapter 7: the simulated readings of lab:trw-rope-join, which the lab figures share.

These are simulated readings, not a measurement. A real run of the lab should replace them (the doubt issue of the
chapter asks for one). They were computed once from eq:trw-coefficients and rounded as a reader would write them down,
and the table of 06-trw-rope-join.md prints the same numbers.

Three ropes are weighed on a kitchen scale: a cord A of 0.0200 kg/m, a clothesline B of 0.0800 kg/m and a thin cord C
of 0.0100 kg/m. B is joined to A, then to C, with a short loop of thread (about 0.1 g), under one tension F_T = 20.0 N, so Z2/Z1 = sqrt(mu2/mu1) and the
tension drops out of R and T. A pulse is sent from each side of each join. Each height is the mean of five pulses,
read on the video against a metre stick at a mark 0.80 m from the join on each side, to 0.1 mm. The model of the
readings: the ideal R h_i and T h_i of a join with no mass, times Q = 0.96 for the loss in the rope over the 1.60 m
from the first mark to the second, plus a random error of about 0.4 mm. R and T are printed to two decimals and every
number of the analysis is computed from the printed values.
"""

from __future__ import annotations

import math

import numpy as np

FT = 20.0                                   # N, the tension of both ropes
MU = {"A": 0.0200, "B": 0.0800, "C": 0.0100}   # kg/m, from the kitchen scale
MARK = 0.80                                 # m, from the join to each mark
Q_MODEL = 0.96                              # the loss of height over 2 MARK in the model of the readings
SIG_H = 0.4                                 # mm, the error of a mean height

RUNS = [("A", "B"), ("B", "A"), ("C", "B"), ("B", "C")]   # (from, into)
HI = np.array([42.4, 37.6, 45.2, 36.3])     # mm, the incident pulse at the first mark
HR = np.array([-13.2, 12.0, -20.9, 16.6])   # mm, the reflected pulse at the first mark
HT = np.array([27.3, 48.2, 22.9, 51.3])     # mm, the transmitted pulse at the second mark

RATIO = np.array([math.sqrt(MU[b] / MU[a]) for a, b in RUNS])      # Z2/Z1 from the scale
R_TH = (1 - RATIO) / (1 + RATIO)
T_TH = 2 / (1 + RATIO)
R = np.round(HR / HI, 2)                    # the measured coefficients, as printed
T = np.round(HT / HI, 2)
SIG_R = np.round(SIG_H / HI * np.sqrt(1 + R ** 2), 2)   # about 0.01
Q = np.round(T - R, 2)                      # 1 + R = T at the join, so T - R is the loss factor of each run
Q_MEAN = round(float(np.mean(Q)), 2)
RATIO_MEAS = np.round(1 - 2 * R / T, 2)     # Z2/Z1 from R/T, which the loss does not change
ENERGY = np.round(R ** 2 + RATIO * T ** 2, 2)   # R^2 + (Z2/Z1) T^2 with the printed R, T

V = {k: math.sqrt(FT / m) for k, m in MU.items()}     # m/s
Z = {k: math.sqrt(FT * m) for k, m in MU.items()}     # kg/s

# the readings follow the model to within about two random errors
assert all(abs(HR - Q_MODEL * R_TH * HI) < 2.5 * SIG_H)
assert all(abs(HT - Q_MODEL * T_TH * HI) < 2.5 * SIG_H)
assert list(np.round(RATIO, 2)) == [2.0, 0.5, 2.83, 0.35]
assert list(R) == [-0.31, 0.32, -0.46, 0.46] and list(T) == [0.64, 1.28, 0.51, 1.41]
assert list(Q) == [0.95, 0.96, 0.97, 0.95] and Q_MEAN == 0.96
assert list(RATIO_MEAS) == [1.97, 0.5, 2.8, 0.35], RATIO_MEAS
assert list(ENERGY) == [0.92, 0.92, 0.95, 0.91], ENERGY
assert all(SIG_R == 0.01)
assert abs(V["A"] - 31.6) < 0.05 and abs(V["B"] - 15.8) < 0.05 and abs(V["C"] - 44.7) < 0.05
assert abs(Z["A"] - 0.632) < 5e-4 and abs(Z["B"] - 1.265) < 5e-4 and abs(Z["C"] - 0.447) < 5e-4

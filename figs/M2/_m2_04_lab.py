"""M2, Chapter 4: the simulated readings of lab:cpl-coupled-pendulums and the analysis of Section 4.6. Not a
measurement.

The readings are the files of data/M2/cpl-coupled-pendulums/extract/, made by its fetch.py from the model of the cord
(eq:cpl-lab-modes, see its README.md). `model` is the same model, in full precision, from the printed lengths L, D, S
and d and g = 9.81 m/s^2: the sag h = sqrt(((S - d)/2)^2 - ((D - d)/2)^2), omega1 = sqrt(g/(L + h)),
omega2 = sqrt(g/(L + h d/D)) and T_b = 2 pi/(omega2 - omega1).

The analysis, as in the table of the section: omega = 2 pi 20/t20 for each pure mode, with the error 0.03 s of t20;
T_b from the first and the last time of rest, with the error 0.5 s of each; 2 pi/(omega2 - omega1) with the errors
of the two omegas; and the model T_b from the sag that was read, with its error 1.5 mm.
"""

from __future__ import annotations

import math
import os

import numpy as np

from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "M2", "cpl-coupled-pendulums", "extract")

G, L, D, S = 9.81, 0.50, 1.20, 1.22      # m/s^2 and m
DT20, DREST, DH = 0.03, 0.5, 0.0015      # s, s, m: the errors of the readings


def sag(d: float) -> float:
    """The sag h (m) of the knots of a cord of length S between ties D apart, when the knots are d apart."""
    return math.sqrt(((S - d) / 2) ** 2 - ((D - d) / 2) ** 2)


def omegas(h: float, d: float) -> tuple[float, float]:
    """omega1 and omega2 (rad/s) of eq:cpl-lab-modes."""
    return math.sqrt(G / (L + h)), math.sqrt(G / (L + h * d / D))


def model(d: float) -> tuple[float, float, float, float]:
    """h (m), omega1, omega2 (rad/s) and T_b (s) of the model for the distance d (m), in full precision."""
    h = sag(d)
    w1, w2 = omegas(h, d)
    return h, w1, w2, 2 * math.pi / (w2 - w1)


RUNS = ph.read_table(os.path.join(DATA, "runs.csv"))
REST = ph.read_table(os.path.join(DATA, "rest.csv"))
DS = RUNS["d_m"]


def rest_times(d: float) -> np.ndarray:
    """The times of rest of bottle 1 (s) in the run with the distance d."""
    return REST["t_s"][np.isclose(REST["d_m"], d)]


def analysis() -> list[dict]:
    """One row of the analysis table for each run."""
    out = []
    for d, h_cm, t1, t2 in zip(DS, RUNS["h_cm"], RUNS["t20_mode1_s"], RUNS["t20_mode2_s"]):
        w1, w2 = 2 * math.pi * 20 / t1, 2 * math.pi * 20 / t2
        dw = w1 * DT20 / t1
        r = rest_times(d)
        nb = len(r) - 1
        tm = 2 * math.pi / (w2 - w1)
        h = h_cm / 100
        m1, m2 = omegas(h, d)
        mp1, mp2 = omegas(h + DH, d)
        tbm = 2 * math.pi / (m2 - m1)
        out.append(dict(d=d, w1=w1, w2=w2, tb=(r[-1] - r[0]) / nb, dtb=DREST * math.sqrt(2) / nb, tm=tm,
                        dtm=tm * math.sqrt(2) * dw / (w2 - w1), tbm=tbm, dtbm=abs(2 * math.pi / (mp2 - mp1) - tbm)))
    return out

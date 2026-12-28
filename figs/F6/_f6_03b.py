"""F6, Chapter 3, Fitting nonlinear models, Sections 3.4 to 3.6: the numbers and helpers of the figures of part 2.

The fits use the functions of _f6_03.py, which repeat examples/F6/nlfit. The damped sine is Ring of nlfit.go with
A = 1 and f = 2 Hz, made by ringData of nlfit_test.go and rounded to 0.001; it is the set of the moving figure
nlf-start. Misra1a and MGH09 are the NIST problems of data/F6/nist-strd-nonlinear/extract, fitted with u = 1 from
the starts of NIST. The spectrum of the glass is the simulated set of data/F6/phone-resonance/extract. The asserts
at the end check the values that the text prints, which the tests of nlfit_test.go check in Go.
"""
import csv
import json
import math
import os

import numpy as np

from _f6_03 import EXTRACT, HERE, chi2, covariance, gauss_newton, lm

GLASS = os.path.join(HERE, "..", "..", "data", "F6", "phone-resonance", "extract")

# The damped sine A exp(-t) cos(2 pi f t): A = 1, f = 2 Hz, t = 0, 0.05, ..., 3 s, u = 0.05.
RING_T = 0.05 * np.arange(61)
RING_Y = np.array([1.034, 0.85, 0.308, -0.14, -0.653, -0.72, -0.693, -0.268, 0.269, 0.505, 0.724, 0.423, 0.127,
                   -0.202, -0.382, -0.477, -0.36, -0.108, 0.187, 0.324, 0.375, 0.242, 0.076, -0.003, -0.284,
                   -0.313, -0.257, -0.129, 0.218, 0.272, 0.276, 0.137, -0.034, -0.123, -0.176, -0.205, -0.172,
                   -0.148, 0.113, 0.161, 0.142, 0.112, 0.059, -0.07, -0.081, -0.15, -0.118, -0.086, 0.014, 0.113,
                   -0.006, 0.043, -0.026, -0.045, -0.042, -0.111, -0.043, 0.021, -0.003, 0.033, 0.064])
RING_U = 0.05


def ring(t, p):
    return p[0] * np.exp(-t) * np.cos(2 * math.pi * p[1] * t)


def ring_chi2(a, f):
    return chi2(ring, RING_T, RING_Y, RING_U, [a, f])


def profile(f):
    """The chi-square at the frequency f with the best amplitude, which enters linearly: A = sum y g / sum g^2."""
    g = np.exp(-RING_T) * np.cos(2 * math.pi * f * RING_T)
    a = float(RING_Y @ g / (g @ g))
    return a, ring_chi2(a, f)


def misra1a(x, b):
    return b[0] * (1 - np.exp(-b[1] * x))


def mgh09(x, b):
    return b[0] * (x * x + x * b[1]) / (x * x + x * b[2] + b[3])


def nist(name, file):
    """The readings, and the certified values with the two starts, of a NIST problem."""
    with open(os.path.join(EXTRACT, file), encoding="utf-8") as fh:
        rows = [(float(r["x"]), float(r["y"])) for r in csv.DictReader(fh)]
    with open(os.path.join(EXTRACT, "certified.json"), encoding="utf-8") as fh:
        c = json.load(fh)["problems"][name]
    par = c["parameters"]
    return (np.array([x for x, _ in rows]), np.array([y for _, y in rows]),
            {"b": [float(q["value"]) for q in par], "start1": [float(q["start1"]) for q in par],
             "start2": [float(q["start2"]) for q in par], "rss": float(c["residual_sum_of_squares"])})


def line(f, p):
    """The amplitude spectrum of a ring near its peak, Line of nlfit.go."""
    z = 2 * (f - p[1]) / p[2]
    return p[0] / np.sqrt(1 + z * z)


def glass(file, lo=0.0, hi=1e9):
    with open(os.path.join(GLASS, file), encoding="utf-8") as fh:
        rows = [(float(r["f_hz"]), float(r["amplitude"])) for r in csv.DictReader(fh)]
    rows = [(f, a) for f, a in rows if lo <= f <= hi]
    return np.array([f for f, _ in rows]), np.array([a for _, a in rows])


def digits(v, c):
    return 11.0 if v == c else max(0.0, min(11.0, -math.log10(abs(v - c) / abs(c))))


# ---------------------------------------------------------------------------------------- the numbers of the text
RING_GOOD, _, ok1 = lm(ring, RING_T, RING_Y, RING_U, [0.5, 1.5])
RING_BAD, _, ok2 = lm(ring, RING_T, RING_Y, RING_U, [0.5, 3.5])
PG, PB = RING_GOOD[-1], RING_BAD[-1]
assert ok1 and ok2 and len(RING_GOOD) == 11 and len(RING_BAD) == 20
assert [round(v, 4) for v in PG] == [1.0398, 2.0074] and round(ring_chi2(*PG), 2) == 64.12
assert [round(v, 4) for v in PB] == [0.1277, 3.4693] and round(ring_chi2(*PB), 1) == 2419.2
assert round(ring_chi2(0, 1), 1) == 2455.2
VR = covariance(ring, RING_T, RING_Y, RING_U, PG)
assert [round(math.sqrt(VR[j, j]), 4) for j in (0, 1)] == [0.0213, 0.0050]

MX, MY, MC = nist("Misra1a", "misra1a.csv")
MISRA, MISRA_TRIALS, ok = lm(misra1a, MX, MY, 1.0, MC["start1"])
assert ok and len(MISRA) == 38 and sum(1 for _, k in MISRA_TRIALS if not k) == 32
assert round(chi2(misra1a, MX, MY, 1.0, MISRA[0])) == 10780 and round(MISRA[1][0], 2) == 674.17
assert round(chi2(misra1a, MX, MY, 1.0, MISRA[3]), 2) == 19.86 and round(MISRA[30][0], 2) == 280.09
assert min(digits(v, c) for v, c in zip(MISRA[-1], MC["b"])) > 9.5

GX, GY, GC = nist("MGH09", "mgh09.csv")
MGH_LM, MGH_TRIALS, ok = lm(mgh09, GX, GY, 1.0, GC["start1"])
assert ok and abs(len(MGH_LM) - 193) <= 2
MGH_RSS = [chi2(mgh09, GX, GY, 1.0, p) for p in MGH_LM]
assert round(MGH_RSS[0], 2) == 897.55 and round(MGH_RSS[10], 5) == 0.00191 and round(MGH_RSS[140], 6) == 0.000714
assert abs(MGH_RSS[-1] / GC["rss"] - 1) < 1e-9
MGH_GN, ok = gauss_newton(mgh09, GX, GY, 1.0, GC["start2"], 1000)
PF = MGH_GN[-1]
assert ok and abs(len(MGH_GN) - 98) <= 2 and round(chi2(mgh09, GX, GY, 1.0, PF), 8) == 4.2367e-4
POLE = (-PF[2] + math.sqrt(PF[2] ** 2 - 4 * PF[3])) / 2
assert round(POLE, 4) == 0.4343 and round(-PF[1], 4) == 0.4148

HF, HA = glass("held.csv", 725, 845)
HELD, _, ok = lm(line, HF, HA, 1.0, [22.66, 785.16, 10])
PH = HELD[-1]
SH = math.sqrt(chi2(line, HF, HA, 1.0, PH) / (len(HF) - 3))
assert ok and len(HF) == 41 and [round(PH[0], 2), round(PH[1], 2), round(PH[2], 2)] == [23.14, 783.85, 12.20]
assert round(SH, 3) == 0.167

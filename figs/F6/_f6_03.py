"""F6, Chapter 3, Fitting nonlinear models: the numbers of the chapter and the helpers of its figures.

The functions repeat the Go code of examples/F6/nlfit: the Jacobian by central differences with the step 6e-6 of each
parameter, the step of (J^T J + lambda diag J^T J) delta = J^T r, Gauss-Newton, Levenberg-Marquardt with lambda
changed tenfold, and the covariance (J^T J)^-1. The two simulated data sets are those of the text, made by Simulate
with the seeds of nlfit_test.go and rounded to 0.001. Eckerle4 is the NIST problem of
data/F6/nist-strd-nonlinear/extract. The asserts at the end check the values that the text prints.
"""
import csv
import json
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
EXTRACT = os.path.join(HERE, "..", "..", "data", "F6", "nist-strd-nonlinear", "extract")

# The simulated decay: A = 1, tau = 0.8 s, t = 0, 0.1, ..., 3 s, u = 0.02.
T = np.arange(31) / 10
DECAY_Y = np.array([0.989, 0.889, 0.800, 0.680, 0.612, 0.544, 0.461, 0.415, 0.366, 0.292,
                    0.301, 0.249, 0.213, 0.186, 0.166, 0.160, 0.133, 0.092, 0.106, 0.101,
                    0.065, 0.121, 0.039, 0.090, 0.080, 0.077, 0.051, 0.050, 0.052, 0.044, -0.026])
U = 0.02

# The simulated resonance: H = 1, f0 = 880 Hz, Gamma = 4 Hz, f = 860, 861, ..., 900 Hz, u = 0.02.
F = 860.0 + np.arange(41)
LOR_Y = np.array([-0.022, -0.012, 0.027, 0.030, 0.041, -0.022, 0.030, 0.046, 0.028, 0.041,
                  0.060, 0.061, 0.064, 0.092, 0.097, 0.133, 0.182, 0.324, 0.496, 0.772,
                  1.017, 0.794, 0.505, 0.300, 0.198, 0.158, 0.098, 0.061, 0.066, 0.022,
                  0.035, 0.080, 0.010, 0.025, -0.005, 0.031, 0.011, 0.069, 0.002, -0.003, 0.006])


def decay(t, p):
    return p[0] * np.exp(-t / p[1])


def lorentz(f, p):
    z = 2 * (f - p[1]) / p[2]
    return p[0] / (1 + z * z)


def damped(t, p):
    return p[0] * np.exp(-t / p[1]) * np.cos(p[2] * t + p[3])


def eckerle(x, b):
    z = (x - b[2]) / b[1]
    return b[0] / b[1] * np.exp(-z * z / 2)


def eckerle4():
    """The wavelengths, the transmittances, and the certified values of Eckerle4."""
    with open(os.path.join(EXTRACT, "eckerle4.csv"), encoding="utf-8") as fh:
        rows = [(float(r["x"]), float(r["y"])) for r in csv.DictReader(fh)]
    with open(os.path.join(EXTRACT, "certified.json"), encoding="utf-8") as fh:
        c = json.load(fh)["problems"]["Eckerle4"]
    par = c["parameters"]
    return (np.array([x for x, _ in rows]), np.array([y for _, y in rows]),
            {"b": [float(q["value"]) for q in par], "sd": [float(q["sd"]) for q in par],
             "start1": [float(q["start1"]) for q in par], "start2": [float(q["start2"]) for q in par],
             "rss": float(c["residual_sum_of_squares"]), "s": float(c["residual_standard_deviation"])})


EX, EY, CERT = eckerle4()


def resid(f, x, y, u, p):
    return (y - f(x, p)) / u


def chi2(f, x, y, u, p):
    r = resid(f, x, y, u, p)
    return float(r @ r)


def jacobian(f, x, u, p):
    p = np.asarray(p, float)
    J = np.zeros((len(x), len(p)))
    for j in range(len(p)):
        h = 6e-6 * abs(p[j]) or 6e-6
        q = p.copy()
        q[j] = p[j] + h
        up = f(x, q)
        q[j] = p[j] - h
        J[:, j] = (up - f(x, q)) / (2 * h) / u
    return J


def step(J, r, lam):
    A = J.T @ J
    A[np.diag_indices_from(A)] *= 1 + lam
    return np.linalg.solve(A, J.T @ r)


def small(d, p, tol=1e-8):
    return all(abs(d[j]) <= tol * (abs(p[j]) + tol) for j in range(len(p)))


def gauss_newton(f, x, y, u, p0, nmax):
    """The path of Gauss-Newton from p0, at most nmax steps, and whether it converged."""
    p, path = np.array(p0, float), [np.array(p0, float)]
    for _ in range(nmax):
        try:
            d = step(jacobian(f, x, u, p), resid(f, x, y, u, p), 0.0)
        except np.linalg.LinAlgError:
            break
        if not np.all(np.isfinite(d)):
            break
        p = p + d
        path.append(p.copy())
        if small(d, p):
            return path, True
    return path, False


def lm(f, x, y, u, p0, nmax=1000):
    """Levenberg-Marquardt as LM in nlfit.go: the path, the trials (lambda, taken), and whether it converged."""
    p, lam = np.array(p0, float), 1e-3
    c = chi2(f, x, y, u, p)
    path, trials = [p.copy()], []
    while len(path) <= nmax and lam < 1e20:
        J, r = jacobian(f, x, u, p), resid(f, x, y, u, p)
        while lam < 1e20:
            try:
                d = step(J, r, lam)
            except np.linalg.LinAlgError:
                lam *= 10
                continue
            if small(d, p):
                return path, trials, True
            q = p + d
            cq = chi2(f, x, y, u, q)
            if not cq < c:
                trials.append((lam, False))
                lam *= 10
                continue
            trials.append((lam, True))
            p, c = q, cq
            path.append(p.copy())
            lam /= 10
            break
    return path, trials, False


def covariance(f, x, y, u, p, scale=False):
    J = jacobian(f, x, u, p)
    V = np.linalg.inv(J.T @ J)
    if scale:
        V *= chi2(f, x, y, u, p) / (len(x) - len(p))
    return V


def log_decay(t, y):
    """The old trick: a straight line through (t, ln y) for y > 0, every point with the same weight."""
    keep = y > 0
    s, i = np.polyfit(t[keep], np.log(y[keep]), 1)
    return math.exp(i), -1 / s, int(keep.sum())


# ---------------------------------------------------------------------------------------- the numbers of the text
DECAY_LM, DECAY_TRIALS, ok = lm(decay, T, DECAY_Y, U, [0.5, 2])
assert ok and len(DECAY_LM) == 8 and sum(1 for _, k in DECAY_TRIALS if not k) == 3
PD = DECAY_LM[-1]
VD = covariance(decay, T, DECAY_Y, U, PD)
assert [round(v, 4) for v in PD] == [0.9996, 0.8003]
assert round(chi2(decay, T, DECAY_Y, U, PD), 2) == 33.45
assert [round(math.sqrt(VD[j, j]), 4) for j in (0, 1)] == [0.0126, 0.0153]
assert round(VD[0, 1] / math.sqrt(VD[0, 0] * VD[1, 1]), 3) == -0.665
LOG_A, LOG_TAU, LOG_N = log_decay(T, DECAY_Y)
assert (round(LOG_A, 3), round(LOG_TAU, 3), LOG_N) == (0.868, 0.916, 30)
DECAY_GN, ok = gauss_newton(decay, T, DECAY_Y, U, [0.5, 2], 10)
assert not ok and [round(v, 3) for v in DECAY_GN[1]] == [0.893, -0.727]
DECAY_GN_NEAR, ok = gauss_newton(decay, T, DECAY_Y, U, [0.9, 0.9], 10)
assert ok and len(DECAY_GN_NEAR) == 7

LOR_LM, _, ok = lm(lorentz, F, LOR_Y, U, [0.8, 879, 6])
PL = LOR_LM[-1]
VL = covariance(lorentz, F, LOR_Y, U, PL)
SL = np.sqrt(np.diag(VL))
RHO_HG = VL[0, 2] / (SL[0] * SL[2])
assert ok and [round(PL[0], 4), round(PL[1], 3), round(PL[2], 3)] == [0.9991, 880.018, 3.991]
assert [round(v, 4) for v in SL] == [0.0159, 0.0320, 0.0901] and round(RHO_HG, 3) == -0.706
assert round(chi2(lorentz, F, LOR_Y, U, PL), 2) == 39.26
Q = PL[1] / PL[2]
UQ = Q * math.sqrt(VL[1, 1] / PL[1] ** 2 + VL[2, 2] / PL[2] ** 2 - 2 * VL[1, 2] / (PL[1] * PL[2]))
assert round(Q, 1) == 220.5 and round(UQ, 2) == 4.98

ECK_LM, _, ok = lm(eckerle, EX, EY, 1.0, CERT["start2"])
assert ok and all(abs(a - b) < 1e-8 * abs(b) for a, b in zip(ECK_LM[-1], CERT["b"]))
VE = covariance(eckerle, EX, EY, 1.0, CERT["b"], scale=True)
assert all(abs(math.sqrt(VE[j, j]) / CERT["sd"][j] - 1) < 1e-6 for j in range(3))
ECK_RES = EY - eckerle(EX, CERT["b"])

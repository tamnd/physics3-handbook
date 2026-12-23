"""F4, Chapter 6: the shared numbers and tools of the figures of diffusion and waves (sections 1, 2 and 5 to 7).

- the drop of the opening: a food dye in set gelatine with D = 4.0e-10 m^2/s and the starting width sigma0 = 1.0 mm,
  sigma^2 = sigma0^2 + 2 D t: 3.88, 70.12 and 208.36 mm^2 at 1 h, 1 day and 3 days (asserted);
- the hot spot on a thin copper rod: D = 1.16e-4 m^2/s (401 / (8960 * 385) = 1.1625e-4, rounded), a Gaussian bump
  40 K high and sigma0 = 2.0 mm wide at t = 0; widths 3.95, 7.10 and 13.8 mm and peaks 20.3, 11.3 and 5.81 K at 0.05,
  0.2 and 0.8 s (asserted);
- the guitar string: plain steel 0.254 mm across, density 7850 kg/m^3, length 0.648 m, E at 329.63 Hz, so
  mu = 3.9777e-4 kg/m, c = 2 L f = 427.20 m/s and F_T = 72.592 N (asserted);
- air at 20 C: gamma = 1.400, p0 = 101325 Pa, rho0 = 1.204 kg/m^3, c = 343.25 m/s (asserted);
- gauss(x, s, h): the bump h exp(-x^2 / (2 s^2)); width(s0, d, t): sqrt(s0^2 + 2 d t);
- the ground: soil(), the hourly soil temperatures of data/F4/uscrn-soil (Lincoln 11 SW, 2024) at 5, 10, 20, 50 and
  100 cm, t in days from 2024-01-01 00:00 UTC at the middle of each hour; yearly(t, v), the fit of a + A cos(w (t - tp))
  with the period 365.25 d; the fitted d = 4.1778 m from ln A and 4.2653 m from the lag (asserted); the round model
  12.9 C, 11.3 K, d = 4.2 m, the surface peak on day 207;
- the grid: jacobi(n, sweeps), the plate with one edge at 60 C and three at 20 C; explicit(r, steps), the spike 40 K
  high at the middle of 41 points with the ends at 0;
- the lab: lab_photos() and lab_fit(), the seven simulated photos of the dye in gelatine and the weighted line through
  sigma^2 against t, D = 3.972e-10 m^2/s with the standard uncertainty 0.063e-10 m^2/s (asserted).
"""

from __future__ import annotations

import csv
import datetime
import math
import os

import numpy as np

D_DYE, S0_DYE = 4.0e-10, 1.0e-3
T_DYE = (3600.0, 86400.0, 3 * 86400.0)


def width(s0, d, t):
    return np.sqrt(s0 * s0 + 2 * d * np.asarray(t, float))


S_DYE = [float(width(S0_DYE, D_DYE, t)) for t in T_DYE]
assert [round(s * s * 1e6, 2) for s in S_DYE] == [3.88, 70.12, 208.36]
assert [round(s * 1e3, 1) for s in S_DYE] == [2.0, 8.4, 14.4]

D_CU, S0_CU, H_CU = 1.16e-4, 2.0e-3, 40.0
assert round(401 / (8960 * 385), 6) == 0.000116
T_CU = (0.0, 0.05, 0.2, 0.8)
S_CU = [float(width(S0_CU, D_CU, t)) for t in T_CU]
P_CU = [H_CU * S0_CU / s for s in S_CU]
assert [round(s * 1e3, 2) for s in S_CU[1:3]] == [3.95, 7.10] and round(S_CU[3] * 1e3, 1) == 13.8
assert [round(p, 1) for p in P_CU[1:3]] == [20.3, 11.3] and round(P_CU[3], 2) == 5.81

RHO_ST, D_WIRE, L_G, F_E = 7850.0, 0.254e-3, 0.648, 329.63
MU_G = RHO_ST * math.pi * D_WIRE ** 2 / 4
C_G = 2 * L_G * F_E
FT_G = MU_G * C_G ** 2
assert round(MU_G, 8) == 3.9777e-4 and round(C_G, 2) == 427.20 and round(FT_G, 3) == 72.592

GAMMA, P0, RHO_AIR = 1.400, 101325.0, 1.204
C_AIR = math.sqrt(GAMMA * P0 / RHO_AIR)
assert round(C_AIR, 2) == 343.25


def gauss(x, s, h=1.0):
    x = np.asarray(x, float)
    return h * np.exp(-x * x / (2 * s * s))


HERE = os.path.dirname(os.path.abspath(__file__))
SOIL = os.path.join(HERE, "..", "..", "data", "F4", "uscrn-soil", "extract", "lincoln-2024-soil.csv")
Z_SOIL = (0.05, 0.10, 0.20, 0.50, 1.00)
P_YEAR = 365.25
W_DAY = 2 * math.pi / P_YEAR                       # rad per day
OMEGA = 2 * math.pi / (P_YEAR * 86400)            # rad per second
assert round(OMEGA, 12) == 1.99102e-7


def soil():
    """(t in days from 2024-01-01 00:00 UTC at the middle of each hour, the 8778 x 5 temperatures in C)."""
    with open(SOIL, encoding="utf-8") as fh:
        rows = list(csv.reader(line for line in fh if not line.startswith("#")))
    assert rows[0] == ["utc_date", "utc_time", "t5", "t10", "t20", "t50", "t100"] and len(rows) == 8779
    t0 = datetime.datetime(2024, 1, 1)
    t = np.array([((datetime.datetime.strptime(r[0] + r[1], "%Y%m%d%H%M") - t0).total_seconds() - 1800) / 86400
                  for r in rows[1:]])
    return t, np.array([[float(v) for v in r[2:]] for r in rows[1:]])


def yearly(t, v):
    """The least-squares fit of a + A cos(w (t - tp)): (a, A, tp in days)."""
    m = np.column_stack([np.ones_like(t), np.cos(W_DAY * t), np.sin(W_DAY * t)])
    c = np.linalg.lstsq(m, v, rcond=None)[0]
    return float(c[0]), math.hypot(c[1], c[2]), (math.atan2(c[2], c[1]) / W_DAY) % P_YEAR


T_SOIL, V_SOIL = soil()
FITS = [yearly(T_SOIL, V_SOIL[:, k]) for k in range(5)]
assert [round(f[1], 3) for f in FITS] == [11.594, 10.821, 10.652, 10.032, 8.963]
assert [round(f[2], 2) for f in FITS] == [205.63, 209.33, 211.46, 214.56, 220.31]
SLOPE_A, LNA0 = np.polyfit(Z_SOIL, np.log([f[1] for f in FITS]), 1)
SLOPE_P, DAY0 = np.polyfit(Z_SOIL, [f[2] for f in FITS], 1)
D_AMP, D_LAG = -1 / SLOPE_A, 1 / (SLOPE_P * W_DAY)
assert round(D_AMP, 4) == 4.1778 and round(D_LAG, 4) == 4.2653 and round(SLOPE_P, 3) == 13.629
TBAR, A0_G, D_G, DAY_G = 12.9, 11.3, 4.2, 207.0
assert round(OMEGA * D_G ** 2 / 2, 10) == 1.7561e-6


def ground(z, t):
    """The round model of Lincoln at the depth z in m and the day t."""
    return TBAR + A0_G * np.exp(-z / D_G) * np.cos(W_DAY * (np.asarray(t, float) - DAY_G) - z / D_G)


N_PLATE, T_HOT, T_COLD = 8, 60.0, 20.0


def jacobi(n, sweeps):
    """Jacobi sweeps on n intervals: the grid after the sweeps (row n is the hot edge) and the centre after each."""
    u = np.full((n + 1, n + 1), T_COLD)
    u[n, :] = T_HOT
    c = []
    for _ in range(sweeps):
        v = u.copy()
        v[1:-1, 1:-1] = 0.25 * (u[2:, 1:-1] + u[:-2, 1:-1] + u[1:-1, 2:] + u[1:-1, :-2])
        u = v
        c.append(u[n // 2, n // 2])
    return u, np.array(c)


J_SPIKE, H_SPIKE, N_STEPS = 41, 40.0, 50


def explicit(r, steps=N_STEPS):
    u = np.zeros(J_SPIKE)
    u[J_SPIKE // 2] = H_SPIKE
    for _ in range(steps):
        v = u.copy()
        v[1:-1] = u[1:-1] + r * (u[2:] - 2 * u[1:-1] + u[:-2])
        u = v
    return u


LAB_T = (1.0, 3.0, 6.0, 12.0, 24.0, 48.0, 72.0)          # hours
LAB_X = np.arange(-30.0, 30.01, 0.5)                     # mm, the vertical through the centre
LAB_A24, LAB_ASTAR, LAB_WIN = 0.6, 0.0467, (0.05, 1.0)


def lab_sigma(t):
    return math.sqrt((S0_DYE * 1e3) ** 2 + 2 * D_DYE * t * 3600 * 1e6)


def lab_photos(seed=6072026):
    """The seven simulated photos: the absorbance on LAB_X with 3 % and 0.008 of noise and a scale error of 1.5 %.
    For each: (t, true sigma, A, z, the points used, the fitted sigma, its uncertainty, the edge seen, the line)."""
    rng = np.random.default_rng(seed)
    s24 = lab_sigma(24.0)
    out = []
    for t in LAB_T:
        s = lab_sigma(t)
        a = LAB_A24 * (s24 / s) ** 2
        A = a * np.exp(-LAB_X ** 2 / (2 * s * s))
        A = A * (1 + 0.03 * rng.standard_normal(LAB_X.size)) + 0.008 * rng.standard_normal(LAB_X.size)
        z = LAB_X * (1 + 0.015 * rng.standard_normal())
        sel = (A > LAB_WIN[0]) & (A < LAB_WIN[1])
        x2, y = z[sel] ** 2, np.log(A[sel])
        m = np.column_stack([np.ones_like(x2), x2])
        p = np.linalg.lstsq(m, y, rcond=None)[0]
        c = float(np.sum((y - m @ p) ** 2)) / (x2.size - 2) * np.linalg.inv(m.T @ m)
        sig = math.sqrt(-1 / (2 * p[1]))
        us = math.hypot(sig * 0.5 * math.sqrt(c[1, 1]) / abs(p[1]), 0.015 * sig)
        seen = z[A > LAB_ASTAR]
        out.append((t, s, A, z, sel, sig, us, (seen.max() - seen.min()) / 2, p))
    return out


def lab_fit(rows):
    """The weighted line sigma^2 = q0 + k t: ((q0, k), the covariance, chi^2, sigma^2, u(sigma^2))."""
    t = np.array([r[0] for r in rows])
    q = np.array([r[5] ** 2 for r in rows])
    u = np.array([2 * r[5] * r[6] for r in rows])
    w = 1 / u ** 2
    m = np.column_stack([np.ones_like(t), t])
    c = np.linalg.inv(m.T @ (w[:, None] * m))
    p = c @ m.T @ (w * q)
    return p, c, float(np.sum(w * (q - m @ p) ** 2)), q, u


LAB = lab_photos()
LAB_P, LAB_C, LAB_CHI2, LAB_Q, LAB_U = lab_fit(LAB)
assert [round(r[5], 3) for r in LAB] == [2.018, 3.040, 4.271, 6.154, 8.190, 11.771, 14.535]
assert [round(r[6], 3) for r in LAB] == [0.035, 0.052, 0.069, 0.096, 0.127, 0.191, 0.256]
assert [round(r[7], 1) for r in LAB] == [6.4, 8.8, 11.4, 15.3, 18.4, 22.7, 24.8]
assert round(LAB_P[1], 3) == 2.860 and round(math.sqrt(LAB_C[1, 1]), 3) == 0.046 and round(LAB_CHI2, 2) == 8.76
assert round(LAB_P[0], 2) == 1.14 and round(math.sqrt(LAB_C[0, 0]), 2) == 0.15
D_LAB = LAB_P[1] / 7200 * 1e-6
assert round(D_LAB * 1e13) == 3972 and round(math.sqrt(LAB_C[1, 1]) / 7200 * 1e-6 * 1e13) == 63

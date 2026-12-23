"""F4, Chapter 7: the shared numbers and tools of the figures of sections 5 and 6 (the plate and the lab).

- the plate: width a along the hot edge y = 0, length b into the plate, the hot edge u0 above the other three; the
  steady excess u = sum over odd n of 4 u0/(n pi) sin(n pi x/a) sinh(n pi (b - y)/a)/sinh(n pi b/a); the square plate
  a = b = 20 cm with the hot edge at 70 C and the others at 20 C has 32.500 C at the centre (asserted), and the first
  mode by itself gives 32.686 C;
- the lab rod: the aluminium rod of the opening (D = 9.79e-5 m^2/s, L = 0.30 m, the sensors at 7.5, 15, 22.5 and
  30 cm), the end x = 0 in water at 70 C, the top insulated, the start 20 C, with a loss to the air beta (T - T_air)
  through the foam, beta = 9.0e-4 1/s. With m^2 = beta/D the steady excess is U cosh(m (L - x))/cosh(m L); the modes
  sin(kappa_n x), kappa_n = (2n - 1) pi/(2L), fade at the rates D kappa_n^2 + beta, with the weights
  (2U/L) kappa_n/(m^2 + kappa_n^2);
- the simulated readings: every second from t = -60 s (the rod in the air) to 1200 s, each sensor with its own offset,
  a lag of 3 s, a noise of 0.03 K from random.Random(7).random() through Box and Muller, and the steps of 0.0625 C of
  the sensor; the fits of the lab (offsets from the first minute, a common rate for t >= 300 s, the steady profile
  for U and m, then D and beta) are done here and asserted against the text.
"""

from __future__ import annotations

import math
import random

import numpy as np
from _f4_07 import D_AL, L_AL, T_ROOM, T_WATER, X_SENS

# the plate
A_PL = 0.20
U0_PL = T_WATER - T_ROOM


def plate_u(x, y, b=A_PL, a=A_PL, u0=U0_PL, n_modes=199):
    """The steady excess above the cold edges, in K, at (x, y) in metres; the hot edge is y = 0."""
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    s = np.zeros(np.broadcast(x, y).shape)
    for n in range(1, n_modes + 1, 2):
        k = n * math.pi / a
        # sinh(k (b - y))/sinh(k b), written with exponentials that do not overflow
        ratio = np.exp(-k * y) * (1 - np.exp(-2 * k * (b - y))) / (1 - math.exp(-2 * k * b))
        s = s + 4 * u0 / (n * math.pi) * np.sin(k * x) * ratio
    return s


def centre_first(u0=U0_PL):
    """The first mode by itself at the centre of the square plate."""
    return 4 * u0 / math.pi * math.sinh(math.pi / 2) / math.sinh(math.pi)


def isotherm(lev, b=A_PL, a=A_PL, u0=U0_PL, nx=121):
    """The isotherm u = lev as (x, y) points in metres, from the corner (0, 0) to the corner (a, 0) of the hot edge.

    Along each line x = constant u falls from u0 at the hot edge to 0 at the far edge, so y is found by bisection,
    with 1999 modes so that the series holds close to the hot edge."""
    xs = a * (0.5 - 0.5 * np.cos(np.linspace(0, math.pi, nx)))[1:-1]
    lo = np.full_like(xs, 1e-6)
    hi = np.full_like(xs, b)
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        hot = plate_u(xs, mid, b=b, a=a, u0=u0, n_modes=1999) > lev
        lo = np.where(hot, mid, lo)
        hi = np.where(hot, hi, mid)
    return np.concatenate([[[0.0, 0.0]], np.stack([xs, 0.5 * (lo + hi)], axis=1), [[a, 0.0]]])


assert abs(float(plate_u(0.10, 0.10)) - 12.5) < 1e-6
assert round(centre_first(), 3) == 12.686

# the lab rod
BETA = 9.0e-4
M2 = BETA / D_AL
U_LAB = T_WATER - T_ROOM


def kappa(n, L=L_AL):
    return (2 * n - 1) * math.pi / (2 * L)


def lab_model(x, t, D=D_AL, beta=BETA, U=U_LAB, Ta=T_ROOM, L=L_AL, n_modes=400):
    """The rod with the loss to the air, from Ta at t = 0, in C."""
    x = np.asarray(x, float)
    m = math.sqrt(beta / D)
    s = U * np.cosh(m * (L - x)) / math.cosh(m * L)
    if t > 0:
        for n in range(1, n_modes + 1):
            k = kappa(n, L)
            c = 2 * U / L * k / (m * m + k * k)
            s = s - c * np.sin(k * x) * math.exp(-(D * k * k + beta) * t)
    else:
        s = 0 * s
    return Ta + s


OFFS = (0.19, -0.31, 0.12, -0.25)
LAG = 3.0
NOISE = 0.03
STEP = 0.0625
T_LAB = np.arange(-60, 1201, 1.0)


def _gauss(r):
    while True:
        u1, u2 = r.random(), r.random()
        if u1 > 0:
            return math.sqrt(-2 * math.log(u1)) * math.cos(2 * math.pi * u2)


def simulate():
    """The readings of the four sensors, one row for each second of T_LAB, in C."""
    r = random.Random(7)
    true = np.array([[float(lab_model(x, t)) for x in X_SENS] for t in T_LAB])
    out = np.zeros_like(true)
    seen = true[0].copy()
    for i in range(len(T_LAB)):
        seen = seen + (true[i] - seen) * (1 - math.exp(-1.0 / LAG)) if i else seen
        for j in range(4):
            v = seen[j] + OFFS[j] + NOISE * _gauss(r)
            out[i, j] = STEP * round(v / STEP)
    return out


READ = simulate()

# step A: the offsets from the first minute in the air
PRE = T_LAB < 0
MEANS = READ[PRE].mean(axis=0)
TA_FIT = float(MEANS.mean())
CORR = READ - (MEANS - TA_FIT)

# step B: a common rate for t >= 300 s, S_i - A_i exp(-lam t), by Gauss and Newton
LATE = T_LAB >= 300


def _fit_rate():
    t = T_LAB[LATE]
    y = CORR[LATE]
    lam = 1 / 300.0
    for _ in range(50):
        e = np.exp(-lam * t)
        rows, res = [], []
        p = []
        for j in range(4):
            g = np.vstack([np.ones_like(t), -e]).T
            s, a = np.linalg.lstsq(g, y[:, j], rcond=None)[0]
            p.append((s, a))
        J = np.zeros((4 * len(t), 9))
        r = np.zeros(4 * len(t))
        for j, (s, a) in enumerate(p):
            sl = slice(j * len(t), (j + 1) * len(t))
            r[sl] = y[:, j] - (s - a * e)
            J[sl, 2 * j] = 1
            J[sl, 2 * j + 1] = -e
            J[sl, 8] = a * t * e
        dp = np.linalg.lstsq(J, r, rcond=None)[0]
        lam += dp[8]
        if abs(dp[8]) < 1e-12:
            break
    dof = len(r) - 9
    s2 = float(r @ r) / dof
    cov = s2 * np.linalg.inv(J.T @ J)
    return lam, p, cov, math.sqrt(s2)


LAM, PS, COV, SRES = _fit_rate()
S_FIT = np.array([s for s, _ in PS])
US_FIT = np.sqrt(np.diag(COV)[0:8:2])
ULAM = math.sqrt(COV[8, 8])


# step C: the steady profile, Ta + U cosh(m (L - x))/cosh(m L), for U and m
def _fit_steady():
    x = np.array(X_SENS)
    y = S_FIT - TA_FIT
    w = 1 / US_FIT
    U, m = 50.0, 3.0
    for _ in range(60):
        f = U * np.cosh(m * (L_AL - x)) / math.cosh(m * L_AL)
        dU = f / U
        dm = U * ((L_AL - x) * np.sinh(m * (L_AL - x)) * math.cosh(m * L_AL)
                  - np.cosh(m * (L_AL - x)) * L_AL * math.sinh(m * L_AL)) / math.cosh(m * L_AL) ** 2
        J = np.vstack([dU, dm]).T * w[:, None]
        r = (y - f) * w
        d = np.linalg.lstsq(J, r, rcond=None)[0]
        U, m = U + d[0], m + d[1]
        if abs(d[1]) < 1e-13:
            break
    cov = np.linalg.inv(J.T @ J)
    chi2 = float(r @ r)
    return U, m, cov, chi2


U_FIT, M_FIT, COV_ST, CHI2_ST = _fit_steady()
UU_FIT, UM_FIT = (math.sqrt(v) for v in np.diag(COV_ST))

# step D: D and beta
K1 = kappa(1)
D_FIT = LAM / (K1 ** 2 + M_FIT ** 2)
UD_FIT = D_FIT * math.sqrt((ULAM / LAM) ** 2 + (2 * M_FIT * UM_FIT / (K1 ** 2 + M_FIT ** 2)) ** 2)
BETA_FIT = M_FIT ** 2 * D_FIT
D_NOLOSS = LAM / K1 ** 2

# the numbers of the text (06-sep-rod-lab.md)
assert [round(float(v), 3) for v in MEANS] == [20.195, 19.69, 20.115, 19.745] and round(TA_FIT, 3) == 19.936
assert round(LAM * 1e3, 4) == 3.5864 and round(ULAM * 1e6, 2) == 1.86 and round(1 / LAM, 2) == 278.83
assert round(SRES, 3) == 0.035 and int(LATE.sum()) * 4 == 3604
assert [round(float(s), 3) for s in S_FIT] == [62.959, 58.227, 55.487, 54.589] and float(US_FIT.max()) < 0.003
assert round(U_FIT, 3) == 49.984 and round(UU_FIT, 3) == 0.004 and round(TA_FIT + U_FIT, 2) == 69.92
assert round(M_FIT, 4) == 3.0303 and round(UM_FIT, 4) == 0.0006 and round(CHI2_ST, 2) == 1.52
assert round(D_FIT * 1e5, 3) == 9.799 and round(UD_FIT * 1e5, 3) == 0.005 and round(BETA_FIT * 1e4, 2) == 9.0
assert round(D_NOLOSS * 1e4, 3) == 1.308 and round(D_NOLOSS / D_AL - 1, 2) == 0.34
assert round(1 / math.cosh(M_FIT * L_AL), 3) == 0.693
assert [f"{float(v):.2f}" for v in CORR[60 + 120]] == ["49.93", "35.31", "27.01", "24.38"]
assert [f"{float(v):.2f}" for v in CORR[60 + 1200]] == ["62.74", "57.81", "54.88", "53.94"]

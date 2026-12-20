"""M2, Chapter 10, helpers for the ripple lab (lab:dsp-ripples) and the misconceptions.

The readings of the lab are simulated readings, not a measurement; issue #403 asks for a real run. Ripples on clean
water at 20 C (gamma_s = 0.0728 N/m, rho = 998 kg/m^3), 1.5 cm deep, obey omega^2 = (g k + gamma_s k^3/rho) tanh(k
h), the relation that the text states and M5 derives. For each tone the record takes the wavelength of this relation
and adds a random error of 2 percent (one standard deviation, seed 10), then rounds it to 0.01 cm, as a reader who
counts ten crests on a photo with a ruler might. The analysis fits a straight line to omega^2/k against k^2: the
intercept is g and the slope is gamma_s/rho, since tanh(k h) > 0.995 for every tone of the record.
"""

import math
import random

G = 9.81                 # m/s^2, \const{g} of the text
GAMMA_S = 0.0728         # N/m, clean water at 20 C
RHO_W = 998.0            # kg/m^3
H_TRAY = 0.015           # m, depth of the water in the dish
FREQS = (8, 10, 12, 15, 20, 25, 30, 40, 50, 60)     # Hz, the tones of the record
ERR = 0.02               # relative error of one wavelength
LAMP = 1.0               # m, height of the lamp above the paper
SURF = 0.022             # m, height of the water surface above the paper (glass 7 mm, water 15 mm)


def omega_tray(k, gam=GAMMA_S, h=H_TRAY):
    return math.sqrt((G * k + gam * k ** 3 / RHO_W) * math.tanh(k * h))


def k_of_f(f, gam=GAMMA_S, h=H_TRAY):
    w, lo, hi = 2 * math.pi * f, 1e-3, 1e5
    for _ in range(200):
        m = 0.5 * (lo + hi)
        lo, hi = (m, hi) if omega_tray(m, gam, h) < w else (lo, m)
    return 0.5 * (lo + hi)


def lam_of_f(f, gam=GAMMA_S, h=H_TRAY):
    return 2 * math.pi / k_of_f(f, gam, h)


def vp_deep(lam, gam=GAMMA_S):
    """Phase velocity on deep water against the wavelength."""
    k = 2 * math.pi / lam
    return math.sqrt(G / k + gam * k / RHO_W)


_rng = random.Random(10)
RECORD = []              # (f in Hz, lambda in m) as printed in the table
for _f in FREQS:
    _lam = lam_of_f(_f) * (1 + _rng.gauss(0.0, ERR))
    RECORD.append((_f, round(_lam * 100, 2) / 100))


def line_fit(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    sxx = sum((a - mx) ** 2 for a in x)
    b = sum((a - mx) * (c - my) for a, c in zip(x, y)) / sxx
    a = my - b * mx
    s = math.sqrt(sum((c - a - b * xx) ** 2 for xx, c in zip(x, y)) / (n - 2))
    return {"a": a, "b": b, "sa": s * math.sqrt(1 / n + mx ** 2 / sxx), "sb": s / math.sqrt(sxx), "s": s}


KS = [2 * math.pi / lam for _, lam in RECORD]
VPS = [f * lam for f, lam in RECORD]
X = [k * k for k in KS]                                        # rad^2/m^2
Y = [(2 * math.pi * f) ** 2 / k for (f, _), k in zip(RECORD, KS)]   # m/s^2
FIT = line_fit(X, Y)
G_FIT, DG_FIT = FIT["a"], FIT["sa"]
GAM_FIT, DGAM_FIT = FIT["b"] * RHO_W, FIT["sb"] * RHO_W


def vp_fit(lam):
    k = 2 * math.pi / lam
    return math.sqrt(G_FIT / k + FIT["b"] * k)


LAM_MIN_FIT = 2 * math.pi * math.sqrt(FIT["b"] / G_FIT)
V_MIN_FIT = (4 * G_FIT * FIT["b"]) ** 0.25

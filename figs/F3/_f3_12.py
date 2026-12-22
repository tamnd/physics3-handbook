"""F3, Chapter 12: the shared tools of the figures of First-order differential equations.

- the coffee of ex:fod-coffee: the room at TA = 20 C, the readings 80 C at 0 and 60 C at 10 min, so the time constant
  TAU = 10 min/ln 1.5 = 24.663 min, and cooling(t) = TA + (T0 - TA) exp(-t/TAU) of eq:fod-cooling-solution;
- radon-222 of ex:fod-radon: the half-life 3.8232 d of the LNHB table (chiste2010);
- ussa(): the U.S. Standard Atmosphere of data/F3/ussa1976 (z in km, T in K, p in Pa), and scale_height(T) = R T/(M g)
  in km with R = 8.314462618 J/(mol K) and g_n = 9.80665 m/s^2 of constants.yaml and the molar mass of air
  M = 0.0289644 kg/mol of the standard;
- the RC circuit of ex:fod-rc-charge: R = 10 kOhm, C = 100 microfarad, so RC = 1.000 s, and E = 9.0 V;
- the coffee filter of ex:fod-filter: the terminal speed 1.20 m/s, g = 9.81 m/s^2, v(t) = vt tanh(g t/vt) for the
  quadratic drag of eq:fod-tanh and vt (1 - exp(-g t/vt)) for linear drag with the same terminal speed;
- euler(f, y0, h, n) and heun(f, y0, h, n): the steps of eq:fod-euler and eq:fod-heun, giving back all the values.
"""

from __future__ import annotations

import csv
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
USSA_CSV = os.path.join(HERE, "..", "..", "data", "F3", "ussa1976", "extract", "atmosphere.csv")

TA, T0, T10 = 20.0, 80.0, 60.0
TAU = 10.0 / math.log((T0 - TA) / (T10 - TA))
RN_HALF = 3.8232
R_GAS, M_AIR, G_N = 8.314462618, 0.0289644, 9.80665
RC, EMF = 1.0, 9.0
G, VT = 9.81, 1.20


def cooling(t, t0: float = T0, ta: float = TA, tau: float = TAU):
    return ta + (t0 - ta) * np.exp(-np.asarray(t, float) / tau)


def ussa():
    with open(USSA_CSV) as f:
        rows = list(csv.DictReader(f))
    z = np.array([float(r["z_km"]) for r in rows])
    t = np.array([float(r["T_K"]) for r in rows])
    p = np.array([float(r["p_Pa"]) for r in rows])
    return z, t, p


def scale_height(t: float) -> float:
    """R T/(M g_n) in km."""
    return R_GAS * t / (M_AIR * G_N) / 1e3


def v_quad(t, vt: float = VT, g: float = G):
    return vt * np.tanh(g * np.asarray(t, float) / vt)


def v_lin(t, vt: float = VT, g: float = G):
    return vt * (1 - np.exp(-g * np.asarray(t, float) / vt))


def z_quad(t, vt: float = VT, g: float = G):
    return vt * vt / g * np.log(np.cosh(g * np.asarray(t, float) / vt))


def euler(f, y0: float, h: float, n: int, t0: float = 0.0) -> np.ndarray:
    ys = [y0]
    for k in range(n):
        ys.append(ys[-1] + h * f(t0 + k * h, ys[-1]))
    return np.array(ys)


def heun(f, y0: float, h: float, n: int, t0: float = 0.0) -> np.ndarray:
    ys = [y0]
    for k in range(n):
        t, y = t0 + k * h, ys[-1]
        k1 = f(t, y)
        k2 = f(t + h, y + h * k1)
        ys.append(y + h * (k1 + k2) / 2)
    return np.array(ys)

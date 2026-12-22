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
- euler(f, y0, h, n) and heun(f, y0, h, n): the steps of eq:fod-euler and eq:fod-heun, giving back all the values;
- psat(T): the vapour pressure of water in kPa at T in C, from the saturation equation of IAPWS (wagner2002);
- the cups of sec:fod-limits: the loss by contact and radiation with the time constant TAU_S = 40 min, and for an open
  cup an evaporation term B_EVAP (psat(T) - psat(Ta))/TAU_S, with B_EVAP set so that evaporation carries half the loss
  at 80 C in a room at 20 C; cup(t_end, t0, ta, evap) integrates it with the classical Runge-Kutta method of step
  0.01 min, whose result at 60 min agrees with a step of 0.001 min to 1e-12 C;
- LAB_TA and LAB_READINGS: the simulated readings of lab:fod-cooling-mug, one each minute from 0 to 40 min, made from
  cup(.., 78.0, 21.4, evap=True) with a noise of standard deviation 0.05 C (random.seed(12)) and rounded to 0.1 C;
  fit_log(ms) is the least-squares line of ln(T - LAB_TA) against the minutes ms (taylor1997).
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


_PC, _TC = 22.064e3, 647.096
_A = (-7.85951783, 1.84408259, -11.7866497, 22.6807411, -15.9618719, 1.80122502)
_E = (1.0, 1.5, 3.0, 3.5, 4.0, 7.5)


def psat(t_c: float) -> float:
    """The vapour pressure of water in kPa at t_c in C (IAPWS, wagner2002)."""
    T = t_c + 273.15
    th = 1 - T / _TC
    return _PC * math.exp(_TC / T * sum(a * th ** e for a, e in zip(_A, _E)))


TAU_S = 40.0
B_EVAP = 60.0 / (psat(80.0) - psat(20.0))


def cup_rate(T: float, ta: float, evap: bool) -> float:
    r = -(T - ta) / TAU_S
    if evap:
        r -= B_EVAP * (psat(T) - psat(ta)) / TAU_S
    return r


def cup(t_end: float, t0: float = 80.0, ta: float = 20.0, evap: bool = True, h: float = 0.01):
    """The temperature each minute from 0 to t_end by the classical Runge-Kutta method."""
    T, out = t0, [t0]
    per = int(round(1 / h))
    for i in range(1, int(round(t_end / h)) + 1):
        k1 = cup_rate(T, ta, evap)
        k2 = cup_rate(T + h / 2 * k1, ta, evap)
        k3 = cup_rate(T + h / 2 * k2, ta, evap)
        k4 = cup_rate(T + h * k3, ta, evap)
        T += h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if i % per == 0:
            out.append(T)
    return np.array(out)


LAB_TA = 21.4
LAB_READINGS = [77.9, 75.3, 72.8, 70.5, 68.5, 66.4, 64.6, 62.9, 61.1, 59.5, 58.0, 56.7, 55.4, 54.2, 53.0, 51.8,
                50.7, 49.6, 48.7, 47.7, 46.7, 45.9, 45.0, 44.2, 43.5, 42.7, 41.9, 41.3, 40.7, 40.0, 39.4, 38.8,
                38.2, 37.7, 37.1, 36.6, 36.1, 35.6, 35.2, 34.8, 34.3]


def fit_log(ms, ta: float = LAB_TA):
    """The line a + b t through ln(T - ta) at the minutes ms: a, b, the error of b and the spread of the points."""
    x = np.array(ms, float)
    y = np.log(np.array([LAB_READINGS[m] for m in ms]) - ta)
    xb, yb = x.mean(), y.mean()
    sxx = float(((x - xb) ** 2).sum())
    b = float(((x - xb) * (y - yb)).sum()) / sxx
    a = yb - b * xb
    s = math.sqrt(float(((y - a - b * x) ** 2).sum()) / (len(x) - 2))
    return a, b, s / math.sqrt(sxx), s

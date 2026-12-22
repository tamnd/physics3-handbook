"""The shared numbers of the F3 Chapter 14 figures: the three waves and their Fourier coefficients, the partial sums,
the limit of the Gibbs overshoot, and the monthly CO2 means of Mauna Loa with their yearly cycle.

Each wave has the amplitude 1 and the period 1, so the time is in periods. The square wave is +1 on the first half
of the period and -1 on the second; the triangle is even, with its peak +1 at t = 0; the sawtooth rises from -1 to +1
over the period and jumps back at t = 1/2.
"""

import csv
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CO2_MONTHLY = os.path.join(HERE, "..", "..", "data", "F3", "mauna-loa-co2", "extract", "co2-monthly.csv")

GIBBS = 0.0894899      # the limit of the overshoot as a fraction of the jump, (2 Si(pi)/pi - 1)/2


def frac(t):
    """t folded into one period, -1/2 <= t' < 1/2."""
    return np.asarray(t, float) - np.floor(np.asarray(t, float) + 0.5)


def square(t):
    return np.where(frac(t) % 1.0 < 0.5, 1.0, -1.0)


def triangle(t):
    return 1.0 - 4.0 * np.abs(frac(t))


def sawtooth(t):
    return 2.0 * frac(t)


def coeffs(wave: str, n: int) -> tuple[float, float]:
    """(a_n, b_n) of the wave, from the formulas of the text."""
    if wave == "square":
        return 0.0, (4 / (n * math.pi) if n % 2 else 0.0)
    if wave == "triangle":
        return (8 / (n * math.pi) ** 2 if n % 2 else 0.0), 0.0
    if wave == "sawtooth":
        return 0.0, 2 * (-1) ** (n + 1) / (n * math.pi)
    raise ValueError(wave)


WAVES = {"square": square, "triangle": triangle, "sawtooth": sawtooth}


def partial(wave: str, N: int, t, weight=None):
    """The partial sum S_N(t) up to the harmonic N, each harmonic times weight(n) if given."""
    t = np.asarray(t, float)
    s = np.zeros_like(t)
    for n in range(1, N + 1):
        a, b = coeffs(wave, n)
        w = 1.0 if weight is None else weight(n)
        if a or b:
            s = s + w * (a * np.cos(2 * math.pi * n * t) + b * np.sin(2 * math.pi * n * t))
    return s


def numeric_coeffs(f, n: int, m: int = 20000) -> tuple[float, float]:
    """a_n and b_n of f on one period by the midpoint rule with m points."""
    t = (np.arange(m) + 0.5) / m
    y = f(t)
    return 2 * np.mean(y * np.cos(2 * math.pi * n * t)), 2 * np.mean(y * np.sin(2 * math.pi * n * t))


for _w, _f in WAVES.items():
    for _n in range(1, 8):
        assert np.allclose(numeric_coeffs(_f, _n), coeffs(_w, _n), atol=2e-4), (_w, _n)

# the square wave: the first peak of S_N is at t = 1/(2(N + 1)), and its overshoot tends to GIBBS of the jump 2
for _N, _over in ((1, 0.13662), (9, 0.09116), (49, 0.08956), (199, 0.08949)):
    _tp = 0.5 / (_N + 1)
    assert abs((partial("square", _N, _tp) - 1) / 2 - _over) < 1e-5


# ---------------------------------------------------------------------------------------------- the CO2 data
def co2_monthly():
    """The monthly means of data/F3/mauna-loa-co2, 2015 to 2024: decimal dates, means and uncertainties (umol/mol)."""
    ts, cs, us = [], [], []
    with open(CO2_MONTHLY, newline="") as f:
        for row in csv.DictReader(f):
            ts.append(float(row["decimal_date"]))
            cs.append(float(row["co2_umol_mol"]))
            us.append(float(row["unc_umol_mol"]))
    return np.array(ts), np.array(cs), np.array(us)


T_CO2, C_CO2, U_CO2 = co2_monthly()
assert len(T_CO2) == 120 and abs(T_CO2[0] - 2015.0417) < 1e-4 and abs(T_CO2[-1] - 2024.9583) < 1e-4
X_CO2 = T_CO2 - 2020                     # years from the start of 2020, the middle of the record
_N = np.array([[len(X_CO2), X_CO2.sum()], [X_CO2.sum(), (X_CO2 ** 2).sum()]])
CO2_A, CO2_B = np.linalg.solve(_N, np.array([C_CO2.sum(), (X_CO2 * C_CO2).sum()]))
CO2_R = C_CO2 - (CO2_A + CO2_B * X_CO2)  # the record with the trend taken away


def co2_harmonic(n: int) -> tuple[float, float]:
    """a_n and b_n of the yearly cycle from the 120 detrended months, as sums in place of the integrals."""
    w = 2 * math.pi * n * T_CO2
    return 2 * np.mean(CO2_R * np.cos(w)), 2 * np.mean(CO2_R * np.sin(w))


CO2_H = [co2_harmonic(n) for n in (1, 2, 3, 4)]


def co2_cycle(t, harmonics: int = 2):
    """The yearly cycle with the first harmonics, at the time t in years."""
    s = 0.0
    for n in range(1, harmonics + 1):
        a, b = CO2_H[n - 1]
        s = s + a * np.cos(2 * math.pi * n * t) + b * np.sin(2 * math.pi * n * t)
    return s


CO2_FIT = co2_cycle(T_CO2)
CO2_RES = CO2_R - CO2_FIT
assert abs(CO2_A - 412.739) < 1e-3 and abs(CO2_B - 2.4577) < 1e-4
assert np.allclose(CO2_H[0], (-0.858, 2.801), atol=1e-3) and np.allclose(CO2_H[1], (0.726, -0.629), atol=1e-3)
assert abs(math.hypot(*CO2_H[0]) - 2.930) < 1e-3 and abs(math.hypot(*CO2_H[1]) - 0.961) < 1e-3
assert math.hypot(*CO2_H[2]) < 0.04 and math.hypot(*CO2_H[3]) < 0.09
assert abs(np.sqrt(np.mean(CO2_R ** 2)) - 2.243) < 1e-3 and abs(np.sqrt(np.mean(CO2_RES ** 2)) - 0.525) < 1e-3

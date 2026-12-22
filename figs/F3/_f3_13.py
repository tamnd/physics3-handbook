"""F3, Chapter 13: shared numbers and the simulated readings of lab:sod-rc-rlc.

The readings are simulated, not a measurement. They come from the circuits of the lab with part values that differ
from the printed ones within their tolerances (TRUE_*), with a noise of half a count added to each reading of the
10-bit converter and the result rounded to a whole count, from generators with the seeds 2026 (RC) and 2027 (RLC).
"""

import math
import random

import numpy as np

# The RC step: pin -> 10 kOhm -> 100 uF to ground, the converter at the capacitor, a reading every 50 ms.
RC_R, RC_C = 10.0e3, 100e-6          # printed values
TRUE_RC_TAU = 0.962                  # s, the time constant of the simulated circuit
RC_DT, RC_N = 0.050, 61              # s, readings from 0 to 3 s

# The RLC ring: pin -> 100 Ohm -> coil 100 mH (38 Ohm) -> 0.10 uF to ground, two 47 kOhm across the capacitor,
# the converter at their middle, a reading every 16 us.
L_NOM, C_NOM, R_NOM, R_DIV = 0.100, 0.100e-6, 138.0, 94.0e3
TRUE_L, TRUE_C, TRUE_R = 0.104, 0.098e-6, 140.0
RLC_DT, RLC_N = 16e-6, 400
VCC = 5.0


def _counts(v: float, rng: random.Random) -> int:
    return max(0, min(1023, round(v / VCC * 1023 + rng.gauss(0.0, 0.5))))


def _rc_readings() -> list[int]:
    rng = random.Random(2026)
    return [_counts(VCC * (1 - math.exp(-k * RC_DT / TRUE_RC_TAU)), rng) for k in range(RC_N)]


def _rlc_volts(t: np.ndarray) -> np.ndarray:
    """The voltage of the capacitor after the pin steps from 0 to 5 V at t = 0, from the exact solution of
    L i' = 5 - R i - v, C v' = i - v / R_DIV with i = v = 0 at the start."""
    a = np.array([[-TRUE_R / TRUE_L, -1 / TRUE_L], [1 / TRUE_C, -1 / (R_DIV * TRUE_C)]])
    b = np.array([VCC / TRUE_L, 0.0])
    xs = -np.linalg.solve(a, b)                  # the steady state (i, v)
    lam, vec = np.linalg.eig(a)
    coef = np.linalg.solve(vec, -xs)             # start at zero
    out = np.real(np.array([vec @ (coef * np.exp(lam * s)) for s in t]))
    return xs[1] + out[:, 1]


def _rlc_readings() -> list[int]:
    rng = random.Random(2027)
    t = np.arange(RLC_N) * RLC_DT
    return [_counts(v / 2, rng) for v in _rlc_volts(t)]


RC_COUNTS = _rc_readings()
RLC_COUNTS = _rlc_readings()


def rc_volts() -> np.ndarray:
    return np.array(RC_COUNTS) * VCC / 1023


def rlc_volts() -> np.ndarray:
    """The voltage of the capacitor, twice the voltage at the converter."""
    return 2 * np.array(RLC_COUNTS) * VCC / 1023


def line(x, y):
    """Least-squares line y = a + b x with the standard errors of a and b."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    n = len(x)
    b, a = np.polyfit(x, y, 1)
    r = y - a - b * x
    s2 = float(r @ r) / (n - 2)
    sxx = float(((x - x.mean()) ** 2).sum())
    return float(a), float(b), math.sqrt(s2 * (1 / n + x.mean() ** 2 / sxx)), math.sqrt(s2 / sxx)


def rc_fit(t_max: float = 2.5):
    """The line through ln(5 - V) for the readings up to t_max, which gives -1/tau."""
    v = rc_volts()
    t = np.arange(RC_N) * RC_DT
    m = t <= t_max + 1e-9
    return line(t[m], np.log(VCC - v[m]))


def rlc_extremes():
    """The times and the sizes |V - V_f| of the extremes of the ring, a local maximum of |V - V_f| over five
    readings on each side, with V_f the mean of the last 100 readings, while the size is above 0.20 V."""
    v = rlc_volts()
    vf = float(v[-100:].mean())
    d = np.abs(v - vf)
    out = []
    for k in range(5, RLC_N - 5):
        if d[k] >= d[k - 5:k + 6].max() and d[k] > 0.20 and (not out or k - out[-1][0] > 10):
            out.append((k, float(d[k])))
    return vf, [(k * RLC_DT, s) for k, s in out]


def rlc_crossings():
    """The times at which V crosses V_f, by linear interpolation between two readings."""
    v = rlc_volts()
    vf = float(v[-100:].mean())
    d = v - vf
    out = []
    for k in range(RLC_N - 1):
        if d[k] != 0 and d[k] * d[k + 1] < 0 and (not out or k * RLC_DT - out[-1] > 5 * RLC_DT):
            out.append((k + d[k] / (d[k] - d[k + 1])) * RLC_DT)
    return out

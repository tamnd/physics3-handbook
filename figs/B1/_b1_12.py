"""B1, Chapter 12: the data and the models that the figures of the chapter share.

The data: NHTSA test 10146, a 2018 Toyota Camry into a rigid wall at 57.09 km/h. data/M1/nhtsa-crash-pulse holds the
four accelerometers under the rear seat (1 ms steps); car() takes their mean, with the deceleration positive, and
integrates it from contact (t = 0) with the trapezoid rule to the speed and the distance. data/B1/nhtsa-occupant holds
the dummies (0.2 ms steps, J211 filtered): occupant() gives the chest deceleration, its speed and distance from the
same integrals, and the resultant head acceleration in g.

The models:
- The stopping distance d = v t_r + v^2 / (2 mu g) (eq:saf-stopping), with mu = 0.8 dry and 0.5 wet (wong2008).
- The spring front and the spring liner: a half sine of peak v w and duration pi / w, w = sqrt(k / m)
  (eq:saf-spring-peak); the constant-force liner: a constant deceleration over s = v^2 / (2 a) (eq:saf-liner).
- The head injury criterion (eq:saf-hic): the largest (t2 - t1) mean(a)^2.5 over windows of at most 15 ms, a in g.
"""

from __future__ import annotations

import csv
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PULSE = os.path.join(HERE, "..", "..", "data", "M1", "nhtsa-crash-pulse", "extract", "pulse.csv")
OCCUPANT = os.path.join(HERE, "..", "..", "data", "B1", "nhtsa-occupant", "extract", "occupant.csv")

G = 9.80665  # m/s^2, the standard g of the text (const g_n) and the unit g of crash tests
V0 = 57.09 / 3.6  # m/s, the speed of the Camry at contact
MASS = 1719.0  # kg, the test mass of the Camry
HEAD = 4.7  # kg, the mass of the headform of the helmet tests
V_DROP = 5.42  # m/s, the flat-anvil speed of EN 1078
MU = {"dry": 0.8, "wet": 0.5}
T_R = 1.5  # s, the reaction time of the chapter


def _rows(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(ln for ln in fh if not ln.startswith("#")))


def cumulative(t, y, y0: float = 0.0) -> np.ndarray:
    """The running trapezoid integral of y(t) from t[0], plus y0."""
    t, y = np.asarray(t, float), np.asarray(y, float)
    return y0 + np.concatenate([[0.0], np.cumsum(0.5 * (y[1:] + y[:-1]) * np.diff(t))])


def car():
    """t (s, from contact), the deceleration (m/s^2, positive), the speed (m/s) and the distance (m) of the cabin."""
    rows = _rows(PULSE)
    t = np.array([float(r["t_s"]) for r in rows])
    a = -np.array([np.mean([float(r[k]) for k in r if k != "t_s"]) for r in rows])
    keep = t >= -1e-9
    t, a = t[keep], a[keep]
    v = cumulative(t, -a, V0)
    return t, a, v, cumulative(t, v)


def occupant(who: str = "driver"):
    """t (s, from contact), the chest deceleration (m/s^2, positive), the chest speed and distance from the same
    integrals as the cabin, and the resultant head acceleration (g)."""
    rows = _rows(OCCUPANT)
    t = np.array([float(r["t_s"]) for r in rows])
    a = -np.array([float(r[who + "_chest_x_m_s2"]) for r in rows])
    head = np.array([float(r[who + "_head_g"]) for r in rows])
    keep = t >= -1e-9
    t, a, head = t[keep], a[keep], head[keep]
    v = cumulative(t, -a, V0)
    return t, a, v, cumulative(t, v), head


def stop_parts(v_kmh: float, mu: float, tr: float = T_R) -> tuple[float, float]:
    """The reaction distance and the braking distance (m) of eq:saf-stopping."""
    v = v_kmh / 3.6
    return v * tr, v * v / (2 * mu * G)


def half_sine(peak: float, duration: float, n: int = 400):
    """The samples (t, a) of a half sine of the given peak and duration."""
    t = np.linspace(0.0, duration, n + 1)
    return t, peak * np.sin(math.pi * t / duration)


def spring_pulse(v0: float, d: float):
    """The peak (m/s^2) and the duration (s) of a spring stop from v0 over the crush d."""
    return v0 * v0 / d, math.pi * d / (2 * v0)


def hic(t, a_g, wmax: float = 0.015):
    """HIC15 of samples a(t) in g on even steps: (value, t1, t2, mean of the window in g)."""
    t, a_g = np.asarray(t, float), np.asarray(a_g, float)
    dt = t[1] - t[0]
    c = cumulative(t, a_g)
    best = (0.0, t[0], t[0], 0.0)
    for k in range(1, min(int(round(wmax / dt)), len(t) - 1) + 1):
        w = k * dt
        mean = (c[k:] - c[:-k]) / w
        val = w * np.clip(mean, 0.0, None) ** 2.5
        i = int(np.argmax(val))
        if val[i] > best[0]:
            best = (float(val[i]), float(t[i]), float(t[i + k]), float(mean[i]))
    return best

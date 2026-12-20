"""M2, Chapter 2: the shared numbers and tools of the figures of Damping.

The damped oscillator m x'' + b x' + k x = 0, written as x'' + gamma x' + omega0^2 x = 0 with gamma = b/m. Each
motion here is the exact solution of the text (@eq:dmp-underdamped, the critical and the strong solutions of
Section 2.3), and `rk4` integrates the equation step by step so that the figures can check the formulas against it.
"""

from __future__ import annotations

import math

import numpy as np

from phb.figlib import style

G = 9.81  # m/s^2, \const{g} of the book

# The worked examples of the chapter
SWING_L = 2.5                                   # m, the swing of the opening (Section 2.4)
SWING_LAMBDA = math.log(2) / 10                 # halves its amplitude in 10 swings (ex:dmp-swing)
SWING_Q = math.pi / SWING_LAMBDA                # 45.3
GUITAR_F, GUITAR_Q = 196.0, 1000.0              # the G string (ex:dmp-guitar)
CAR_M, CAR_K, CAR_RATIO = 1200.0, 8.0e4, 0.3    # kg, N/m, b/b_c (ex:dmp-car-critical, [slaski2011])
CAR_W0 = math.sqrt(CAR_K / CAR_M)               # 8.165 rad/s
CAR_GAMMA = 2 * CAR_RATIO * CAR_W0              # 4.90 1/s


def omega_d(w0: float, gam: float) -> float:
    """The angular frequency of weak damping, sqrt(w0^2 - gamma^2/4)."""
    return math.sqrt(w0 * w0 - gam * gam / 4)


def from_rest(t, w0: float, gam: float, x0: float = 1.0):
    """The motion released from rest at x0, in each of the three regimes."""
    t = np.asarray(t, float)
    if abs(gam - 2 * w0) < 1e-12 * w0:
        return x0 * (1 + w0 * t) * np.exp(-w0 * t)
    if gam < 2 * w0:
        wd = omega_d(w0, gam)
        phi = math.atan2(gam / 2, wd)
        return x0 * np.exp(-gam * t / 2) * np.cos(wd * t - phi) / math.cos(phi)
    q = math.sqrt(gam * gam / 4 - w0 * w0)
    sp, sm = -gam / 2 + q, -gam / 2 - q
    return x0 * (sm * np.exp(sp * t) - sp * np.exp(sm * t)) / (sm - sp)


def velocity_from_rest(t, w0: float, gam: float, x0: float = 1.0, h: float = 1e-6):
    """The velocity of `from_rest`, by a central difference."""
    t = np.asarray(t, float)
    return (from_rest(t + h, w0, gam, x0) - from_rest(t - h, w0, gam, x0)) / (2 * h)


def rk4(w0: float, gam: float, x0: float, v0: float, t1: float, n: int, force=None):
    """Integrate x'' = -gamma x' - w0^2 x (+ force(x, v), a force per mass) from 0 to t1 in n steps of RK4.
    Gives back the arrays t, x, v."""
    def acc(x, v):
        a = -gam * v - w0 * w0 * x
        return a + (force(x, v) if force else 0.0)

    h = t1 / n
    ts = np.linspace(0, t1, n + 1)
    xs = np.empty(n + 1)
    vs = np.empty(n + 1)
    x, v = x0, v0
    xs[0], vs[0] = x, v
    for i in range(n):
        k1x, k1v = v, acc(x, v)
        k2x, k2v = v + h * k1v / 2, acc(x + h * k1x / 2, v + h * k1v / 2)
        k3x, k3v = v + h * k2v / 2, acc(x + h * k2x / 2, v + h * k2v / 2)
        k4x, k4v = v + h * k3v, acc(x + h * k3x, v + h * k3v)
        x += h * (k1x + 2 * k2x + 2 * k3x + k4x) / 6
        v += h * (k1v + 2 * k2v + 2 * k3v + k4v) / 6
        xs[i + 1], vs[i + 1] = x, v
    return ts, xs, vs


def peaks(t, x):
    """The times and the values of the maxima of a sampled curve (parabola through each local maximum)."""
    out_t, out_x = [], []
    for i in range(1, len(x) - 1):
        if x[i] > x[i - 1] and x[i] >= x[i + 1]:
            y0, y1, y2 = x[i - 1], x[i], x[i + 1]
            d = (y0 - y2) / (2 * (y0 - 2 * y1 + y2)) if (y0 - 2 * y1 + y2) != 0 else 0.0
            out_t.append(t[i] + d * (t[1] - t[0]))
            out_x.append(y1 - (y0 - y2) * d / 4)
    return np.array(out_t), np.array(out_x)


def settle_time(w0: float, gam: float, eps: float, t1: float, n: int = 40001) -> float:
    """The time after which the motion from rest at 1 stays within +-eps of zero."""
    t = np.linspace(0, t1, n)
    x = np.abs(from_rest(t, w0, gam))
    out = np.where(x > eps)[0]
    if len(out) == 0:
        return 0.0
    i = out[-1]
    if i + 1 >= n:
        raise ValueError("t1 too short")
    # linear interpolation between the last sample outside and the first inside
    return float(t[i] + (x[i] - eps) / (x[i] - x[i + 1]) * (t[i + 1] - t[i]))


def energy_from_rest(t, w0: float, gam: float):
    """E/E0 of the motion from rest at 1: (v^2 + w0^2 x^2)/w0^2, with E0 the energy at the start."""
    x = from_rest(t, w0, gam)
    v = velocity_from_rest(t, w0, gam)
    return (v * v + w0 * w0 * x * x) / (w0 * w0)


def split_jumps(xs, ys, jump: float):
    """Cut a sampled curve into pieces where y jumps by more than `jump`, so that a step is not drawn as a slope."""
    xs, ys = np.asarray(xs, float), np.asarray(ys, float)
    cuts = np.where(np.abs(np.diff(ys)) > jump)[0] + 1
    return [(a, b) for a, b in zip(np.split(xs, cuts), np.split(ys, cuts), strict=True) if len(a) > 1]


def dashpot(c, p, q, width: float = 0.26, label: str | None = None, color: str = "ink", pos="above"):
    """A dashpot from p (the end of the piston rod) to q (the end of the cylinder): a cylinder open toward p, with
    a piston in it on a rod. Its length is |pq|."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    L = math.hypot(*d)
    u = d / L
    n = np.array([-u[1], u[0]])
    s_open, s_piston, s_end = 0.30 * L, 0.52 * L, 0.78 * L
    w = width / 2
    c.path([p + s_open * u + w * n, p + s_end * u + w * n, p + s_end * u - w * n, p + s_open * u - w * n],
           color=color, width=1.0)
    c.path([p + s_end * u, q], color=color, width=1.0)
    c.path([p, p + s_piston * u], color=color, width=1.0)
    c.path([p + s_piston * u + 0.75 * w * n, p + s_piston * u - 0.75 * w * n], color=color, width=1.6)
    if label:
        c.label(p + 0.54 * L * u + w * n, label, pos=pos, color=color)


def log_scale(c, lo: int, hi: int, length: float, items, unit: str, y_above: float = 0.42, y_below: float = -0.9):
    """A horizontal scale of powers of ten from 10^lo to 10^hi over `length` units of the drawing, with the items
    [(value, words, "above" | "below"), ...] marked by dots and leader lines, and the name of the scale at the end.
    A fourth element of an item sets the height of its words."""
    def X(v):
        return (math.log10(v) - lo) / (hi - lo) * length
    c.path([(0, 0), (length + 0.35, 0)], color="ink", width=style.AXIS, arrow="->")
    c.label((length + 0.35, 0), unit, pos="right", gap=2)
    for item in items:
        v, words, pos = item[:3]
        x = X(v)
        c.point((x, 0), color="accent", r=2.2)
        y = item[3] if len(item) > 3 else (y_above if pos == "above" else y_below)
        c.segment((x, 0) if pos == "above" else (x, -0.5), (x, y), color="muted", width=style.CONSTR)
        c.text((x, y + (0.04 if pos == "above" else -0.04)), words, pos=pos, gap=1)
    for k in range(lo, hi + 1):
        c.tick((X(10.0**k), 0), (0, 1))
        c.label((X(10.0**k), 0), pow10(k), pos="below", gap=2.6, tick=True, halo=True)
    return X


def pow10(k: int) -> str:
    """The tick label 10^k."""
    return "1" if k == 0 else ("10" if k == 1 else f"10^{{{k}}}")

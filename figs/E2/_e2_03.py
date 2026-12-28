"""E2, Chapter 3: the shared numbers and tools of the figures of Diodes.

The circuit parts and the plots (Frame) come from the physics kit, phb.figlib.physics, the diode, the ground and the
closed box from the module of Chapter 1, and the source of a sine from that of Chapter 2. This module adds the model
of the 1N4148 fitted to the points of its data sheet, the operating point of a diode on a load line, the bridge
rectifier with a smoothing capacitor computed step by step, and a small sketch of a waveform with no axes, so that
every figure draws the same curves as the text computes.
"""

from __future__ import annotations

import math

# The 1N4148 at 25 degC: the points of the typical forward curve of the data sheet [vishay2024diode], (mA, V)
SHEET = ((0.1, 0.49), (1.0, 0.615), (10.0, 0.73), (100.0, 0.87))

# The exponential law fitted to them, with a series resistance that bends the top: n, I_S (A), R_s (ohm)
N_ID, I_S, R_S = 2.0, 6.7835e-9, 0.2
K_B, Q_E = 1.380649e-23, 1.602176634e-19
V_T = K_B * 298.15 / Q_E                     # V, 25.69 mV at 25 degC

# The forward voltage against the temperature of the junction, read from the data sheet: (mA, V at -40, V at 150)
TEMP = ((0.1, 0.635, 0.22), (1.0, 0.735, 0.385), (10.0, 0.83, 0.545), (100.0, 0.945, 0.73))

# The rectifiers of the chapter: 9.0 V rms at 50 Hz, a fixed drop of 1.0 V for each diode
V_RMS, F_MAINS, V_F = 9.0, 50.0, 1.0
V_P = math.sqrt(2) * V_RMS                   # V, 12.73
C_SMOOTH, I_LOAD = 1000e-6, 0.100            # F, A


def v_of_i(i: float) -> float:
    """The voltage (V) of the 1N4148 model at the forward current i (A)."""
    return N_ID * V_T * math.log(i / I_S + 1) + i * R_S


def i_of_v(v: float) -> float:
    """The current (A) of the 1N4148 model at the voltage v (V), the inverse of v_of_i, by bisection; with no series
    resistance below 0 V, where the current is the small reverse current -I_S."""
    if v <= 0:
        return I_S * (math.exp(v / (N_ID * V_T)) - 1)
    lo, hi = 0.0, 10.0
    for _ in range(200):
        m = (lo + hi) / 2
        if v_of_i(m) > v:
            hi = m
        else:
            lo = m
    return (lo + hi) / 2


def operating_point(vs: float, r: float) -> tuple[float, float]:
    """The crossing (V, I) of the 1N4148 with the load line V = vs - I r, by bisection on I."""
    lo, hi = 0.0, vs / r
    for _ in range(200):
        i = (lo + hi) / 2
        if v_of_i(i) > vs - i * r:
            hi = i
        else:
            lo = i
    i = (lo + hi) / 2
    return v_of_i(i), i


def temp_line(k: int, t: float) -> float:
    """The forward voltage (V) of the line k of TEMP at the temperature t (degC)."""
    _, a, b = TEMP[k]
    return a + (b - a) * (t + 40) / 190


def smoothed(t_end: float = 0.06, dt: float = 1e-6, vf: float = V_F, c: float = C_SMOOTH, i: float = I_LOAD):
    """The bridge rectifier from V_P at F_MAINS with a capacitor c and a steady load current i, computed step by step
    from the time 0 (a peak of the bumps, the capacitor charged to it). Gives back the lists of the times (s), the
    bumps |v| - 2 vf (V), the voltage of the capacitor (V) and the current through the diodes (A). The source has no
    resistance of its own: while the bumps are above the capacitor, the capacitor follows them, and the diodes carry
    the current of the load and C dv/dt."""
    w = 2 * math.pi * F_MAINS
    ts, bumps, vc, idi = [], [], [], []
    v = V_P - 2 * vf
    prev = v
    for k in range(int(round(t_end / dt)) + 1):
        t = k * dt
        b = abs(V_P * math.cos(w * t)) - 2 * vf
        if b >= v - i * dt / c:
            idi.append(max(c * (b - prev) / dt + i, 0.0) if k else i)
            v = b
        else:
            v -= i * dt / c
            idi.append(0.0)
        prev = v
        ts.append(t)
        bumps.append(max(b, 0.0))
        vc.append(v)
    return ts, bumps, vc, idi


# The numbers that the text prints, checked here
assert abs(V_T - 0.025693) < 1e-6
assert abs(v_of_i(1e-4) - 0.493) < 0.003 and abs(v_of_i(1e-3) - 0.612) < 0.003
assert abs(v_of_i(1e-2) - 0.732) < 0.003 and abs(v_of_i(0.1) - 0.868) < 0.003
assert abs(N_ID * V_T * math.log(10) - 0.1183) < 0.0005
_v, _i = operating_point(5.0, 1000.0)
assert abs(_v - 0.687) < 0.001 and abs(_i - 4.31e-3) < 0.01e-3
_v, _i = operating_point(1.5, 100.0)
assert abs(_v - 0.719) < 0.001 and abs(_i - 7.81e-3) < 0.01e-3
_v, _i = operating_point(5.0, 4300.0)
assert abs(_v - 0.613) < 0.001 and abs(_i - 1.020e-3) < 0.005e-3 and abs(N_ID * V_T / _i - 50.4) < 0.5
assert abs(temp_line(0, 25) - 0.49) < 0.005 and abs(temp_line(3, 25) - 0.87) < 0.005
assert abs((TEMP[1][1] - TEMP[1][2]) / 190 - 1.84e-3) < 0.01e-3


def _ripple():
    ts, _, vc, idi = smoothed()
    period = 1 / (2 * F_MAINS)
    late = [k for k, t in enumerate(ts) if t >= 4 * period - 1e-9]
    vmin = min(vc[k] for k in late)
    on = [ts[k] for k in late if idi[k] > 0 and 4.5 * period < ts[k] < 5 * period]
    return max(vc) - vmin, 5 * period - min(on), max(idi[k] for k in late)


RIPPLE, T_ON, I_PEAK = _ripple()
assert abs(V_P - 2 * V_F - 10.728) < 0.001 and abs(RIPPLE - 0.877) < 0.005
assert abs(T_ON - 1.19e-3) < 0.02e-3 and abs(I_PEAK - 1.56) < 0.03
assert abs(I_LOAD / (2 * F_MAINS * C_SMOOTH) - 1.0) < 1e-9


def sketch(c, x0: float, y0: float, w: float, h: float, f, lo: float, hi: float, color: str = "accent",
           n: int = 160, base: float | None = 0.0):
    """A small sketch of a waveform in the box (x0, y0, w, h) with no axes: f on [0, 1] with values from lo to hi,
    and a thin grey base line at the value `base` (None for none)."""
    from phb.figlib import style

    def at(s, y):
        return (x0 + s * w, y0 + (y - lo) / (hi - lo) * h)

    if base is not None:
        c.path([at(0, base), at(1, base)], color="muted", width=style.CONSTR)
    c.path([at(k / n, f(k / n)) for k in range(n + 1)], color=color, width=style.VECTOR)


def bridge_block(c, diode, x0: float, y0: float, s: float = 0.7, color: str = "ink"):
    """The block of a bridge rectifier: a square of side s with its lower left corner at (x0, y0) and a small diode
    inside that points up, the two terminals of the AC on its left side and the + and - terminals on its right side.
    diode is the drawer of _e2_01, passed in by the figure. Gives back the points (ac_top, ac_bottom, plus, minus)
    of the four terminals."""

    c.path([(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)], color=color, width=0.9, closed=True)
    m = x0 + s / 2
    diode(c, (m, y0 + 0.32 * s), (m, y0 + 0.68 * s), size=0.34 * s, color=color)
    ac_top, ac_bot = (x0, y0 + 0.75 * s), (x0, y0 + 0.25 * s)
    plus, minus = (x0 + s, y0 + 0.75 * s), (x0 + s, y0 + 0.25 * s)
    c.label((x0 + 0.03, y0 + 0.75 * s), r"\sim", pos="right", size="footnotesize", gap=1.0)
    c.label((x0 + 0.03, y0 + 0.25 * s), r"\sim", pos="right", size="footnotesize", gap=1.0)
    c.label((x0 + s - 0.03, y0 + 0.75 * s), "+", pos="left", size="footnotesize", gap=1.0)
    c.label((x0 + s - 0.03, y0 + 0.25 * s), "-", pos="left", size="footnotesize", gap=1.0)
    return ac_top, ac_bot, plus, minus

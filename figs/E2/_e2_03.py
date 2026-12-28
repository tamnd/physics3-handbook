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


# The Zener reference of @sec:dio-zener-led: the BZX55C5V1 [vishay2024bzx55], 5.1 V at 5 mA with a dynamic resistance
# of at most 35 ohm there, fed from a battery of 9.0 V through 680 ohm, with a load of 1.0 mA
V_Z, R_Z, I_ZT = 5.1, 35.0, 5e-3             # V, ohm, A
V_BAT, R_SER, I_OUT = 9.0, 680.0, 1.0e-3     # V, ohm, A
V_KNEE = 0.03                                # V, the width of the bend at the breakdown in the drawn curve


def zener_i(v: float) -> float:
    """The current (A) of the drawn Zener curve at the voltage v (V): the forward curve of the 1N4148 model, and a
    breakdown that passes 5 mA at -5.1 V and has the slope 1/R_Z beyond its bend."""
    v0 = V_Z - I_ZT * R_Z
    x = (-v - v0) / V_KNEE
    rev = V_KNEE / R_Z * (x + math.log1p(math.exp(-x)) if x > 0 else math.log1p(math.exp(x)))
    return i_of_v(v) - rev


# The LEDs: models with the exponential law through the typical forward voltage at 20 mA of the red TLDR5800
# [vishay2015redled] and the green TLHG4400 [vishay2023greenled]; the red one passes 1 mA near 1.65 V, as the curve
# of its data sheet does
N_RED, V_RED = 1.9, 1.80
N_GREEN, V_GREEN = 2.0, 2.40
V_USB, R_LED = 5.0, 330.0                    # V, ohm: the LED of Example ex:dio-led-resistor


def led_i(v: float, n: float, v20: float) -> float:
    """The current (A) of an LED model with the ideality factor n that passes 20 mA at v20 (V)."""
    return 0.020 * math.exp((v - v20) / (n * V_T))


def led_v(i: float, n: float, v20: float) -> float:
    """The voltage (V) of the same model at the current i (A)."""
    return v20 + n * V_T * math.log(i / 0.020)


HC_E = 1239.84                               # V nm: hc/e, so a photon of the wavelength L nm has hc/(eL) eV

# The BPW34 [vishay2011bpw34]: 75 uA for each klx; the drawn curve is the law with n = 1 through the open-circuit
# voltage of 0.35 V at a short-circuit current of 47 uA
PH_PER_KLX = 75e-6                           # A
PD_I_S = 47e-6 / (math.exp(0.35 / V_T) - 1)


def photo_i(v: float, iph: float) -> float:
    """The current (A) of the photodiode at the voltage v (V), counted from anode to cathode, in a light that frees
    the current iph (A)."""
    return PD_I_S * (math.exp(v / V_T) - 1) - iph


# The simulated record of lab:dio-iv: the supply of the board read as 4.95 V on the multimeter, a filter of 1.0 kohm
# and 100 uF, and the sense resistor R of 10 kohm and then 1.0 kohm. Each row is (R ohm, V_A V, V_D V), the means of
# 100 readings, simulated from the 1N4148 model above and from the red LED model, with a noise of 1.5 mV on each.
LAB_REF = 4.95
LAB_1N4148 = ((10e3, 0.344, 0.311), (10e3, 0.474, 0.376), (10e3, 0.731, 0.429), (10e3, 1.495, 0.494),
              (1e3, 0.848, 0.548), (1e3, 1.612, 0.613), (1e3, 2.649, 0.650))
LAB_LED = ((10e3, 1.400, 1.370), (10e3, 1.529, 1.433), (10e3, 1.781, 1.481), (10e3, 2.542, 1.542),
           (1e3, 1.895, 1.594), (1e3, 2.655, 1.654), (1e3, 3.174, 1.675))


def lab_fit(rows):
    """The straight line ln(I/1 A) = a + b V_D fitted by least squares to the rows of the record. Gives back the
    lists of V_D and I, then a, b, the standard error of b, and n = 1/(b V_T)."""
    vs = [vd for _, _, vd in rows]
    cs = [(va - vd) / r for r, va, vd in rows]
    ys = [math.log(i) for i in cs]
    m = len(vs)
    mx, my = sum(vs) / m, sum(ys) / m
    sxx = sum((x - mx) ** 2 for x in vs)
    b = sum((x - mx) * (y - my) for x, y in zip(vs, ys)) / sxx
    a = my - b * mx
    s = math.sqrt(sum((y - a - b * x) ** 2 for x, y in zip(vs, ys)) / (m - 2))
    return vs, cs, a, b, s / math.sqrt(sxx), 1 / (b * V_T)


# The numbers of section 05 and of the lab that the text prints, checked here
assert abs(zener_i(-V_Z) + I_ZT) < 0.05e-3
assert abs((V_BAT - V_Z) / R_SER - 5.74e-3) < 0.01e-3
assert abs(R_Z / (R_SER + R_Z) - 0.049) < 0.001
assert abs(led_v(1e-3, N_RED, V_RED) - 1.654) < 0.001
assert abs((V_USB - V_RED) / R_LED - 9.70e-3) < 0.01e-3
assert abs(math.exp(0.4 / (N_RED * V_T)) - 3600) < 100
assert abs(HC_E / 648 - 1.913) < 0.001 and abs(HC_E / 565 - 2.194) < 0.001
assert abs(V_T * math.log(PH_PER_KLX / PD_I_S + 1) - 0.360) < 0.003
_fd, _fl = lab_fit(LAB_1N4148), lab_fit(LAB_LED)
assert abs(_fd[5] - 2.04) < 0.005 and abs(_fd[5] * _fd[4] / _fd[3] - 0.019) < 0.002
assert abs(_fl[5] - 1.89) < 0.005 and abs(_fl[5] * _fl[4] / _fl[3] - 0.018) < 0.002

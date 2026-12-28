"""E2, Chapter 4: the shared numbers and tools of the figures of Transistors.

The circuit parts and the plots (Frame) come from the physics kit, phb.figlib.physics, and the diode, the ground and
the terminal from the module of Chapter 1. This module adds the two symbols that neither has, the npn transistor and
the n-channel MOSFET, and the models of the two parts of the chapter: the 2N3904 [onsemi2021bjt], with the exponential
law of its base and emitter and the Ebers-Moll equations for its output curves, and the 2N7000 [onsemi2025mosfet],
with a square law fitted to its typical output curves. Every figure draws the same curves as the text computes.
"""

from __future__ import annotations

import math

import numpy as np

PART = 0.9                                   # the width (pt) of wires and parts, as in the physics kit

K_B, Q_E = 1.380649e-23, 1.602176634e-19
V_T = K_B * 298.15 / Q_E                     # V, 25.69 mV at 25 degC

# ---------------------------------------------------------------------------------------------- the 2N3904
# Typical V_BE(on) at V_CE = 1 V read from the curves of the data sheet [onsemi2021bjt], (A, V)
SHEET_VBE = ((1e-3, 0.65), (10e-3, 0.725), (100e-3, 0.87))
# The model: I_C = I_S exp(V_BE'/V_T) at the junction, with a resistance r_E of the emitter in series, so that the
# whole V_BE = V_T ln(I_C/I_S) + r_E I_E; a current gain beta = 150 (the data sheet gives h_FE from 100 to 300 at
# 10 mA), a reverse gain of 1, an Early voltage of 120 V (from h_oe = 8 uS at 1 mA), and in the output curves a
# resistance of 1.5 ohm in series with the collector and the emitter together.
I_S, BETA, BETA_R, V_A, R_E, R_SER = 1.0e-14, 150.0, 1.0, 120.0, 1.0, 1.5
# The limits of the data sheet: V_CEO, I_C, P_D at 25 degC, R_thJA, T_J
V_CEO, I_CMAX, P_MAX, R_TH, T_JMAX = 40.0, 0.200, 0.625, 200.0, 150.0


def vbe_of_ic(ic: float) -> float:
    """The typical V_BE (V) of the 2N3904 model at the collector current ic (A) in the active region."""
    return V_T * math.log(ic / I_S) + R_E * ic * (1 + 1 / BETA)


def _em(vbe: float, vce: float) -> tuple[float, float]:
    """The base and collector currents (A) of the Ebers-Moll model at the inner V_BE and V_CE (V)."""
    vbc = vbe - vce
    ef, er = math.exp(vbe / V_T), math.exp(vbc / V_T)
    it = I_S * (ef - er) * (1 + max(vce, 0.0) / V_A)
    return I_S / BETA * (ef - 1) + I_S / BETA_R * (er - 1), it - I_S / BETA_R * (er - 1)


def _ic_inner(ib: float, vce: float) -> float:
    lo, hi = 0.0, 1.2
    for _ in range(90):
        m = (lo + hi) / 2
        if _em(m, vce)[0] > ib:
            hi = m
        else:
            lo = m
    return _em(lo, vce)[1]


def ic_of(ib: float, vce: float) -> float:
    """The collector current (A) of the 2N3904 model at the base current ib (A) and V_CE (V) at the pins: the inner
    V_CE is found by bisection, so that it and the drop across R_SER add up to vce."""
    if vce <= 0:
        return 0.0
    lo, hi = 0.0, vce
    for _ in range(90):
        m = (lo + hi) / 2
        if m + _ic_inner(ib, m) * R_SER > vce:
            hi = m
        else:
            lo = m
    return _ic_inner(ib, lo)


def on_load_line(ib: float, vcc: float, r: float) -> tuple[float, float]:
    """The operating point (V_CE, I_C) of the model with the base current ib on the load line of r from vcc."""
    lo, hi = 0.0, vcc
    for _ in range(90):
        m = (lo + hi) / 2
        if ic_of(ib, m) > (vcc - m) / r:
            hi = m
        else:
            lo = m
    return lo, (vcc - lo) / r


# ---------------------------------------------------------------------------------------------- the switch
# The pin of an ATmega328P [atmel2015atmega328p]: at least 4.1 V while it gives 20 mA, and 40 mA at most
V_PIN, V_OH_MIN, I_PIN_TEST, I_PIN_MAX = 5.0, 4.1, 20e-3, 40e-3
# The relay of the opening: a coil of 5 V and 70 ohm; its inductance, 0.10 H, is a value of the right size
V_CC, R_COIL, L_COIL = 5.0, 70.0, 0.10
R_BASE = 470.0                               # ohm, the base resistor of both switches of the chapter
V_BE_SAT = 0.95                              # V, the largest V_BE(sat) of the data sheet at 50 mA and 5 mA
V_CE_SAT = 0.2                               # V, the largest V_CE(sat) of the data sheet at 10 mA and 1 mA

# ---------------------------------------------------------------------------------------------- the 2N7000
# The data sheet [onsemi2025mosfet]: V_GS(th) from 0.8 V to 3.0 V at 1 mA; I_D 200 mA, P_D 400 mW. Its typical output
# curves give 0.07, 0.40, 0.82 and 1.28 A at V_GS = 3, 4, 5 and 6 V. A square law with a soft top fits them:
# I_D = K x^2 / (1 + theta x) with x = V_GS - V_0, in saturation, and K (2 x V_DS - V_DS^2) / (1 + theta x) below.
FET_SHEET = ((3.0, 0.07), (4.0, 0.40), (5.0, 0.82), (6.0, 1.28))
K_FET, V_0, THETA = 0.370, 2.49, 0.734       # A/V^2, V, 1/V
V_0_WORST = 2.95                             # V, a part with the largest threshold, 3.0 V at 1 mA
V_TH_MIN, V_TH_MAX = 0.8, 3.0
V_ESP = 3.3                                  # V, the pin of an ESP32


def fet_id(vgs: float, vds: float, v0: float = V_0) -> float:
    """The drain current (A) of the 2N7000 model at V_GS and V_DS (V)."""
    x = vgs - v0
    if x <= 0 or vds <= 0:
        return 0.0
    if vds >= x:
        return K_FET * x * x / (1 + THETA * x)
    return K_FET * (2 * x * vds - vds * vds) / (1 + THETA * x)


def fet_ron(vgs: float, v0: float = V_0) -> float:
    """The resistance (ohm) of the channel of the model at a small V_DS."""
    x = vgs - v0
    return (1 + THETA * x) / (2 * K_FET * x)


def fet_vth(v0: float = V_0) -> float:
    """The V_GS (V) at which the model carries 1 mA in saturation: its threshold as the data sheet defines it."""
    lo, hi = v0, v0 + 1.0
    for _ in range(80):
        m = (lo + hi) / 2
        if fet_id(m, 10.0, v0) > 1e-3:
            hi = m
        else:
            lo = m
    return lo


# The numbers that the text prints, checked here
assert abs(V_T - 0.025693) < 1e-6 and abs(V_T * math.log(10) - 0.0592) < 1e-4
assert abs(vbe_of_ic(1e-3) - 0.652) < 0.003 and abs(vbe_of_ic(10e-3) - 0.720) < 0.003
assert abs(vbe_of_ic(0.1) - 0.870) < 0.003
assert abs(I_S * math.exp(0.60 / V_T) - 0.139e-3) < 0.002e-3 and abs(I_S * math.exp(0.66 / V_T) - 1.43e-3) < 0.01e-3
assert abs(ic_of(20e-6, 5.0) - 3.125e-3) < 0.01e-3 and abs(ic_of(20e-6, 10.0) / ic_of(20e-6, 5.0) - 1.04) < 0.005
assert abs(on_load_line(0.2e-3, V_CC, R_COIL)[0] - 2.85) < 0.01
assert abs(on_load_line(0.2e-3, V_CC, R_COIL)[1] - 30.7e-3) < 0.1e-3
assert on_load_line(6.7e-3, V_CC, R_COIL)[0] < 0.2
assert abs((V_CC - V_CE_SAT) / R_COIL - 68.6e-3) < 0.1e-3
assert abs((V_OH_MIN - V_BE_SAT) / R_BASE - 6.70e-3) < 0.01e-3 and (V_PIN - 0.65) / R_BASE < 9.3e-3
assert all(abs(fet_id(v, 10.0) - i) < 0.012 for v, i in FET_SHEET)
assert abs(fet_ron(4.5) - 1.66) < 0.01 and abs(fet_ron(10.0) - 1.17) < 0.01
assert abs(fet_vth() - 2.54) < 0.01 and abs(fet_vth(V_0_WORST) - 3.00) < 0.01
assert abs(fet_id(V_ESP, 10.0) - 0.152) < 0.001 and abs(fet_ron(V_ESP) - 2.66) < 0.01
assert abs(fet_id(V_ESP, 10.0, V_0_WORST) - 0.036) < 0.001 and abs(fet_ron(V_ESP, V_0_WORST) - 4.85) < 0.01


def _frame(p, q):
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    u = d / float(np.hypot(*d))
    return p, q, u, np.array([-u[1], u[0]])


def npn(c, at, s: float = 0.5, names: bool = True, color: str = "ink", circle: bool = True, flip: bool = False):
    """An npn transistor with its base bar at `at`: the base lead comes in from the left (from the right if flip),
    the collector leaves at the top and the emitter, with its arrow pointing out, at the bottom. s is the height of
    the symbol. Gives back the points of the three leads {"B", "C", "E"}; names=True writes B, C and E beside them."""
    x, y = float(at[0]), float(at[1])
    k = -1 if flip else 1
    h = s / 2
    bar = [(x, y - 0.32 * s), (x, y + 0.32 * s)]
    c.path(bar, color=color, width=1.6)
    b = (x - k * 0.45 * s, y)
    c.path([b, (x, y)], color=color, width=PART)
    cc = (x + k * 0.5 * s, y + h + 0.12 * s)
    ee = (x + k * 0.5 * s, y - h - 0.12 * s)
    c.path([(x, y + 0.14 * s), (x + k * 0.5 * s, y + 0.38 * s), cc], color=color, width=PART)
    c.path([(x, y - 0.14 * s), (x + k * 0.5 * s, y - 0.38 * s), ee], color=color, width=PART)
    c.path([(x + k * 0.22 * s, y - 0.245 * s), (x + k * 0.42 * s, y - 0.34 * s)], color=color, width=PART,
           arrow="->")
    if circle:
        c.circle((x + k * 0.22 * s, y), 0.46 * s, color=color, width=0.6)
    if names:
        c.text((x + k * 0.58 * s, y + 0.33 * s), "C", pos="right" if k > 0 else "left", size="scriptsize",
               color="muted")
        c.text((x + k * 0.58 * s, y - 0.33 * s), "E", pos="right" if k > 0 else "left", size="scriptsize",
               color="muted")
        c.text((x - k * 0.38 * s, y + 0.03 * s), "B", pos="above", size="scriptsize", color="muted")
    return {"B": b, "C": cc, "E": ee}


def nmos(c, at, s: float = 0.5, names: bool = True, color: str = "ink", circle: bool = True, body: bool = True):
    """An n-channel MOSFET of the enhancement kind with its gate plate at `at`: the gate lead comes in from the left,
    the drain leaves at the top and the source at the bottom. The channel is broken into three pieces, the arrow of
    the body points in, the body is joined to the source, and body=True adds the body diode, from the source up to
    the drain. Gives back the points of the three leads {"G", "D", "S"}; names=True writes G, D and S beside them."""
    x, y = float(at[0]), float(at[1])
    h = s / 2
    c.path([(x, y - 0.3 * s), (x, y + 0.3 * s)], color=color, width=1.2)
    g = (x - 0.45 * s, y - 0.18 * s)
    c.path([g, (x, y - 0.18 * s)], color=color, width=PART)
    xc = x + 0.1 * s
    for y0, y1 in ((0.2, 0.36), (-0.08, 0.08), (-0.36, -0.2)):
        c.path([(xc, y + y0 * s), (xc, y + y1 * s)], color=color, width=1.6)
    xd = x + 0.45 * s
    d = (xd, y + h + 0.12 * s)
    src = (xd, y - h - 0.12 * s)
    c.path([(xc, y + 0.28 * s), (xd, y + 0.28 * s), d], color=color, width=PART)
    c.path([(xc, y - 0.28 * s), (xd, y - 0.28 * s), src], color=color, width=PART)
    c.path([(xd, y), (xc + 0.02 * s, y)], color=color, width=PART, arrow="->")
    c.path([(xd, y), (xd, y - 0.28 * s)], color=color, width=PART)
    if body:
        xb = x + 0.75 * s
        c.path([(xd, y + 0.28 * s), (xb, y + 0.28 * s), (xb, y + 0.07 * s)], color=color, width=PART)
        c.path([(xd, y - 0.28 * s), (xb, y - 0.28 * s), (xb, y - 0.07 * s)], color=color, width=PART)
        w = 0.08 * s
        c.path([(xb - w, y - 0.07 * s), (xb + w, y - 0.07 * s), (xb, y + 0.07 * s)], color=color, width=PART,
               closed=True)
        c.path([(xb - w, y + 0.07 * s), (xb + w, y + 0.07 * s)], color=color, width=PART)
    if circle:
        c.circle((x + 0.3 * s, y), 0.52 * s, color=color, width=0.6)
    if names:
        c.text((xd + 0.06 * s, y + 0.62 * s), "D", pos="right", size="scriptsize", color="muted")
        c.text((xd + 0.06 * s, y - 0.62 * s), "S", pos="right", size="scriptsize", color="muted")
        c.text((x - 0.38 * s, y - 0.15 * s), "G", pos="above", size="scriptsize", color="muted")
    return {"G": g, "D": d, "S": src}

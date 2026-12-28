"""E2, Chapter 5: the shared numbers and tools of the figures of Operational amplifiers.

The circuit parts and the plots (Frame) come from the physics kit, phb.figlib.physics, and the diode, the ground and
the terminal from the module of Chapter 1. This module adds the symbol of an operational amplifier, the numbers of
the MCP6002 from its data sheet [microchip2020mcp6002], the closed-loop gain of the amplifiers of the chapter with a
finite open-loop gain, and the photodiode BPW34 of Chapter 3 [vishay2011bpw34], so that every figure draws the same
numbers as the text computes.
"""

from __future__ import annotations

import math

from _e2_03 import PD_I_S, PH_PER_KLX, V_T

PART = 0.9                                   # the width (pt) of wires and parts, as in the physics kit

# ---------------------------------------------------------------------------------------------- the MCP6002
# At 25 degC [microchip2020mcp6002]: the DC open-loop gain, typical and least (dB); the largest input offset (V);
# the typical input bias current (A); the output swing to within 25 mV of each supply with 10 kohm; the supply of
# the chapter, 5.0 V from USB; the gain-bandwidth product (Hz) and the slew rate (V/s), typical
A_DB_TYP, A_DB_MIN = 112.0, 88.0
A_TYP, A_MIN = 10 ** (A_DB_TYP / 20), 10 ** (A_DB_MIN / 20)
V_OS_MAX, I_BIAS = 4.5e-3, 1e-12
V_DD, SWING = 5.0, 0.025
V_LO, V_HI = SWING, V_DD - SWING
V_REF = V_DD / 2
GBW, SLEW = 1.0e6, 0.6e6


def noninv(a: float, beta: float) -> float:
    """The closed-loop gain of a loop with the open-loop gain a and the feedback fraction beta: a/(1 + a beta)."""
    return a / (1 + a * beta)


def inv(a: float, rf: float, rin: float) -> float:
    """The closed-loop gain of an inverting amplifier with the open-loop gain a, from rin and rf."""
    return -(rf / rin) / (1 + (1 + rf / rin) / a)


def clip(v: float) -> float:
    """The output (V) of an MCP6002 on 5.0 V that is asked for v: it stops 25 mV from each supply."""
    return min(V_HI, max(V_LO, v))


# ---------------------------------------------------------------------------------------------- the photodiode
LUX_PER_A = 1e3 / PH_PER_KLX                 # lx for each ampere: 75 uA for each klx of the standard illuminant A


def bare_v(iph: float, r: float) -> float:
    """The voltage (V) of a BPW34 with no bias that drives its current into the resistor r alone: the light current
    iph splits between r and the forward current of the junction, iph = V/r + I_S (exp(V/V_T) - 1)."""
    lo, hi = 0.0, 1.0
    for _ in range(100):
        m = (lo + hi) / 2
        if m / r + PD_I_S * (math.exp(m / V_T) - 1) > iph:
            hi = m
        else:
            lo = m
    return lo


# The numbers that the text prints, checked here
assert abs(A_TYP - 398107) < 1 and abs(A_MIN - 25119) < 1 and abs(A_TYP / A_MIN - 15.85) < 0.01
assert abs((V_HI - V_LO) / A_TYP - 12.4e-6) < 0.05e-6 and abs((V_HI - V_LO) / A_MIN - 197e-6) < 0.5e-6
assert abs(noninv(A_TYP, 1 / 11) - 10.9997) < 0.0001 and abs(noninv(A_MIN, 1 / 11) - 10.9952) < 0.0001
assert abs(1 - noninv(A_MIN, 1 / 11) / 11 - 4.4e-4) < 0.05e-4
assert abs(2.2 / A_TYP - 5.5e-6) < 0.05e-6 and abs(2.2 / A_MIN - 88e-6) < 0.5e-6
assert abs(inv(A_TYP, 100e3, 10e3) + 9.9997) < 0.0001
assert abs(V_DD / 2 * 10 / 60 - 0.417) < 0.001
assert abs(V_HI / 1e6 / PH_PER_KLX * 1e3 - 66.3) < 0.1 and abs(PD_I_S - 5.7e-11) < 0.05e-11
assert abs(bare_v(1e-6, 1e6) - 0.244) < 0.002 and abs(bare_v(75e-6, 1e6) - 0.362) < 0.002
assert abs(1 / (2 * math.pi * 1e6 * 10e-12) - 15.9e3) < 0.1e3


def opamp(c, at, s: float = 0.8, minus_top: bool = True, flip: bool = False, supply: bool = False,
          color: str = "ink", signs: bool = True):
    """An operational amplifier: a triangle of height s whose left side is centred on `at`, pointing right (left if
    flip). The two inputs come in at a quarter of the height above and below the middle, the inverting input on top
    if minus_top, and the output leaves at the tip. supply=True adds the two supply pins at the top and the bottom.
    Gives back the points of the leads {"-", "+", "out", "top", "bot"}."""
    x, y = float(at[0]), float(at[1])
    k = -1 if flip else 1
    h, w = s / 2, 0.9 * s
    c.path([(x, y + h), (x + k * w, y), (x, y - h)], color=color, width=PART, closed=True)
    lead = 0.18 * s
    yt, yb = y + 0.25 * s, y - 0.25 * s
    ym, yp = (yt, yb) if minus_top else (yb, yt)
    pm, pp = (x - k * lead, ym), (x - k * lead, yp)
    c.path([pm, (x, ym)], color=color, width=PART)
    c.path([pp, (x, yp)], color=color, width=PART)
    out = (x + k * (w + 0.12 * s), y)
    c.path([(x + k * w, y), out], color=color, width=PART)
    if signs:
        c.label((x + k * 0.13 * s, ym), "-", pos="center", size="footnotesize", color=color)
        c.label((x + k * 0.13 * s, yp), "+", pos="center", size="footnotesize", color=color)
    xm = x + k * 0.42 * w
    edge = h * (1 - 0.42)                    # the half-height of the triangle at xm
    top, bot = (xm, y + edge + 0.22 * s), (xm, y - edge - 0.22 * s)
    if supply:
        c.path([(xm, y + edge), top], color=color, width=PART)
        c.path([(xm, y - edge), bot], color=color, width=PART)
    return {"-": pm, "+": pp, "out": out, "top": top, "bot": bot}

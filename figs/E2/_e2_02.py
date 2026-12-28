"""E2, Chapter 2: the shared numbers and tools of the figures of Signals in time and frequency.

The circuit parts and the plots (Frame) come from the physics kit, phb.figlib.physics, and the ground, the terminal
and the log axis from the module of Chapter 1. This module adds the symbol of a source of a sine (a circle with one
period of a sine inside), the numbers of the filters of the chapter, and their frequency responses and step
responses, so that every figure draws the same curves as the text computes.
"""

from __future__ import annotations

import cmath
import math

import numpy as np

PART = 0.9                                   # the width (pt) of wires and parts, as in the physics kit

# The RC low-pass of Example ex:sig-corner and of the lab: 10 kohm and 10 nF
R_LP, C_LP = 10.0e3, 10.0e-9                 # ohm, F
FC = 1 / (2 * math.pi * R_LP * C_LP)         # Hz, 1.59 kHz
assert abs(FC - 1591.55) < 0.01

# The series RLC circuit of Example ex:sig-bandpass and of the lab: 10 mH, 100 nF, and three resistances
L_RLC, C_RLC = 10.0e-3, 100.0e-9             # H, F
R_RLC = (100.0, 316.0, 1000.0)               # ohm
W0 = 1 / math.sqrt(L_RLC * C_RLC)            # rad/s
F0 = W0 / (2 * math.pi)                      # Hz, 5033 Hz
assert abs(F0 - 5032.9) < 0.1


def q_of(r: float) -> float:
    """The quality factor of the series circuit with the resistance r (ohm), omega_0 L / R."""
    return W0 * L_RLC / r


def lp(x: float) -> complex:
    """The RC low-pass at x = f / f_c."""
    return 1 / (1 + 1j * x)


def hp(x: float) -> complex:
    """The RC high-pass at x = f / f_c."""
    return 1j * x / (1 + 1j * x)


def db(h: complex | float) -> float:
    """A gain in decibels, 20 log10 |h|."""
    return 20 * math.log10(abs(h))


def phase(h: complex) -> float:
    """The phase of h in degrees."""
    return math.degrees(cmath.phase(h))


def bandpass(x: float, q: float) -> complex:
    """The RLC band-pass, the output across R, at x = f / f_0."""
    return 1 / (1 + 1j * q * (x - 1 / x))


def lowpass2(x: float, q: float) -> complex:
    """The RLC low-pass, the output across C, at x = f / f_0."""
    return 1 / (1 - x * x + 1j * x / q)


def step2(t: float, r: float) -> float:
    """The voltage of the capacitor (per volt of the step) at the time t (s) after a step, from rest."""
    g = r / (2 * L_RLC)
    if t <= 0:
        return 0.0
    if g < W0:
        wd = math.sqrt(W0 * W0 - g * g)
        return 1 - math.exp(-g * t) * (math.cos(wd * t) + g / wd * math.sin(wd * t))
    s1 = -g + math.sqrt(g * g - W0 * W0)
    s2 = -g - math.sqrt(g * g - W0 * W0)
    return 1 - (s2 * math.exp(s1 * t) - s1 * math.exp(s2 * t)) / (s2 - s1)


# The numbers that the text prints, checked here
assert abs(q_of(100.0) - 3.162) < 0.001 and abs(q_of(316.0) - 1.0007) < 0.001 and abs(q_of(1000.0) - 0.3162) < 0.001
assert abs(step2(math.pi / math.sqrt(W0 ** 2 - 5000.0 ** 2), 100.0) - 1.6047) < 0.001
assert abs(db(lp(1.0)) + 3.0103) < 1e-4 and abs(phase(lp(1.0)) + 45) < 1e-9


def ac_source(c, p, q, label: str | None = None, r: float = 0.22, color: str = "ink", side: int = 1):
    """A source of a sine from p to q: a circle with one period of a sine inside, its leads, and its label on the left
    side (side=1) or the right (side=-1)."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    u = d / float(np.hypot(*d))
    n = np.array([-u[1], u[0]])
    m = (p + q) / 2
    c.path([p, m - r * u], color=color, width=PART)
    c.path([m + r * u, q], color=color, width=PART)
    c.circle(m, r, color=color, width=PART)
    # the sine runs across the circle, perpendicular to the leads
    ts = np.linspace(-1, 1, 41)
    c.path([m + 0.6 * r * t * n + 0.35 * r * math.sin(math.pi * t) * u for t in ts], color=color, width=PART)
    if label:
        c.label(m + side * (r + 0.04) * n, label, pos=math.degrees(math.atan2(side * n[1], side * n[0])),
                color=color)


def square_source(c, p, q, label: str | None = None, r: float = 0.22, color: str = "ink", side: int = 1):
    """A source of a square wave from p to q: a circle with one period of a square wave inside."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    u = d / float(np.hypot(*d))
    n = np.array([-u[1], u[0]])
    m = (p + q) / 2
    c.path([p, m - r * u], color=color, width=PART)
    c.path([m + r * u, q], color=color, width=PART)
    c.circle(m, r, color=color, width=PART)
    h, w = 0.35 * r, 0.6 * r
    pts = [(-w, -h), (-w, h), (0, h), (0, -h), (w, -h), (w, h)]
    c.path([m + a * n + b * u for a, b in pts], color=color, width=PART)
    if label:
        c.label(m + side * (r + 0.04) * n, label, pos=math.degrees(math.atan2(side * n[1], side * n[0])),
                color=color)


def log_ticks(c, f, lo: int, hi: int, at: float, names: dict):
    """Decade ticks 10^lo .. 10^hi, named where `names` has a name, and minor ticks, on a Frame whose x data are log10 f."""
    for k in range(lo, hi + 1):
        p = f(k, at)
        c.tick(p, (0, 1), length=3.0)
        if k in names:
            c.label(p, names[k], pos="below", size="footnotesize", gap=2.6, tick=True)
        if k < hi:
            for m in range(2, 10):
                c.tick(f(k + math.log10(m), at), (0, 1), length=1.6)

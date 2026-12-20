"""M2, Chapter 3: the shared numbers and tools of the figures of Driven oscillations and resonance.

The driven oscillator x'' + gamma x' + omega0^2 x = (F0/m) cos(omega t), with Q = omega0/gamma. Each function is the
exact solution of the text: the steady amplitude and lag of @eq:rsn-amplitude and @eq:rsn-lag, the mean power of
@eq:rsn-power, and the motion from rest (steady state plus transient) of Section 3.5. The simulation `driven`
(sims/M2/driven) checks the same formulas by RK4 to a few parts in 1e7. Lengths are in units of the static
displacement F0/k, frequencies in units of omega0.
"""

from __future__ import annotations

import math

import numpy as np

QS = [1, 2, 5, 10, 30]                 # the family of response curves (sims/M2/driven, -q)


def amp(u, q: float):
    """A/(F0/k) at u = omega/omega0: 1/sqrt((1 - u^2)^2 + u^2/Q^2)."""
    u = np.asarray(u, float)
    return 1.0 / np.sqrt((1 - u * u) ** 2 + (u / q) ** 2)


def lag(u, q: float):
    """The phase lag delta in radians, from 0 to pi: tan(delta) = (u/Q)/(1 - u^2)."""
    u = np.asarray(u, float)
    return np.arctan2(u / q, 1 - u * u)


def power(u, q: float):
    """The mean power over its value at resonance: (u/Q)^2 / ((1 - u^2)^2 + (u/Q)^2)."""
    u = np.asarray(u, float)
    return (u / q) ** 2 / ((1 - u * u) ** 2 + (u / q) ** 2)


def lorentz(u, q: float):
    """The Lorentzian of the same height and width: (1/2Q)^2 / ((u - 1)^2 + (1/2Q)^2)."""
    u = np.asarray(u, float)
    h = 0.5 / q
    return h * h / ((u - 1) ** 2 + h * h)


def peak(q: float) -> tuple[float, float]:
    """The position and the height of the peak of the amplitude curve (Q > 1/sqrt 2)."""
    return math.sqrt(1 - 1 / (2 * q * q)), q / math.sqrt(1 - 1 / (4 * q * q))


def half_power(q: float) -> tuple[float, float]:
    """The two frequencies at half the peak power: sqrt(1 + 1/4Q^2) -+ 1/2Q. They differ by exactly 1/Q."""
    r = math.sqrt(1 + 1 / (4 * q * q))
    return r - 0.5 / q, r + 0.5 / q


def from_rest(t, u: float, q: float, w0: float = 2 * math.pi):
    """x/(F0/k) for a drive cos(u w0 t) switched on at t = 0 with the oscillator at rest at x = 0: the steady motion
    A cos(w t - delta) plus the free motion that cancels its position and velocity at t = 0."""
    t = np.asarray(t, float)
    w, g = u * w0, w0 / q
    wd = math.sqrt(w0 * w0 - g * g / 4)
    a, d = float(amp(u, q)), float(lag(u, q))
    xs = a * np.cos(w * t - d)
    # free part e^{-g t/2} (C cos wd t + D sin wd t) with x(0) = 0 and v(0) = 0
    c = -a * math.cos(d)
    dd = (-a * w * math.sin(d) + g / 2 * c) / wd
    return xs + np.exp(-g * t / 2) * (c * np.cos(wd * t) + dd * np.sin(wd * t))


def transmission(u, q: float):
    """The amplitude of a mass on a spring and a damper over the amplitude of the shaken base:
    sqrt(1 + (u/Q)^2) / sqrt((1 - u^2)^2 + (u/Q)^2). It is 1 at u = sqrt 2 for every Q."""
    u = np.asarray(u, float)
    return np.sqrt(1 + (u / q) ** 2) * amp(u, q)


assert abs(peak(5)[1] - 5.025189) < 1e-6 and abs(half_power(5)[0] - 0.904988) < 1e-6
assert abs(float(amp(0.5, 5)) - 1.3216) < 1e-4 and abs(math.degrees(float(lag(2, 5))) - 172.4) < 0.05

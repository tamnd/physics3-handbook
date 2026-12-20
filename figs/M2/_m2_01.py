"""M2, Chapter 1: the shared numbers, models and drawings of the figures of The simple harmonic oscillator.

Each quantity has one colour in every figure of the chapter, so that a reader can follow it from one figure to the
next: the position in the first series colour, the velocity in the second and the acceleration in the third; the
kinetic energy in the second and the potential energy in the fourth. The forces keep the colours of M1 (ph.FORCES).
A figure that uses the series colours draws nothing in the accent.

The record of the opening figure is computed, not measured: `phone_acc` is the acceleration of a phone that bobs with
the period 0.60 s, the amplitude 3.0 cm at the start, and an amplitude that falls as exp(-t/35 s). The pendulum
helpers give the exact period of @eq:period-integral through the arithmetic-geometric mean, and integrate
@eq:sho-pendulum step by step with the classical Runge-Kutta method.
"""

from __future__ import annotations

import math

import numpy as np

from phb.figlib import style, tint
from phb.figlib.physics import PART

G = 9.81  # m/s^2, \const{g} of the book

X, V, ACC = "series1", "series2", "series3"     # position, velocity, acceleration
KIN, POT = "series2", "series4"                 # kinetic and potential energy
DASH = {"series1": "solid", "series2": "dashed", "series3": "dotted", "series4": "dash dot"}  # style.SERIES_DASH
BODY = tint("ink", 0.86)                        # the light grey fill of a block or a bob

# The phone of the opening figure, of ex:sho-phone-max and of the lab.
PHONE_T = 0.60          # s, the period
PHONE_A = 0.030         # m, the amplitude at the start
PHONE_TAU = 35.0        # s, the time in which the amplitude falls by the factor e
PHONE_W = 2 * math.pi / PHONE_T


def phone_acc(t):
    """The vertical acceleration (m/s^2) of the computed record: a cosine of slowly falling size, starting at the
    lowest point (where the acceleration is up and largest)."""
    t = np.asarray(t, float)
    return PHONE_A * PHONE_W ** 2 * np.exp(-t / PHONE_TAU) * np.cos(PHONE_W * t)


# The last swing of the half minute is less than half as large as the first, as index.md says.
assert math.exp(-30 / PHONE_TAU) < 0.5
assert abs(PHONE_A * PHONE_W ** 2 - 3.29) < 0.01


def agm(a: float, b: float) -> float:
    """The arithmetic-geometric mean of a and b."""
    while abs(a - b) > 1e-15 * a:
        a, b = (a + b) / 2, math.sqrt(a * b)
    return a


def period_factor(theta0: float) -> float:
    """T/T0 of a pendulum with the amplitude theta0 (rad): the exact value 1/agm(1, cos(theta0/2))."""
    return 1.0 / agm(1.0, math.cos(theta0 / 2))


def series_factor(theta0: float) -> float:
    """T/T0 from the two-term series @eq:sho-pendulum-correction."""
    return 1.0 + theta0 * theta0 / 16


assert abs(period_factor(math.radians(60)) - 1.0732) < 5e-5
assert abs(series_factor(math.radians(60)) - 1.0685) < 5e-5


def pendulum_rk4(theta0: float, t1: float, n: int = 4000, w0: float = 2 * math.pi):
    """The motion of a pendulum let go from rest at theta0 (rad), from @eq:sho-pendulum with g/L = w0^2, from t = 0
    to t1, in n steps. The default w0 = 2 pi makes the small-angle period 1, so t is in units of T0."""
    h = t1 / n
    th, om = theta0, 0.0
    ts, ths = [0.0], [th]

    def f(a, b):
        return b, -w0 * w0 * math.sin(a)

    for k in range(n):
        k1 = f(th, om)
        k2 = f(th + h / 2 * k1[0], om + h / 2 * k1[1])
        k3 = f(th + h / 2 * k2[0], om + h / 2 * k2[1])
        k4 = f(th + h * k3[0], om + h * k3[1])
        th += h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        om += h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        ts.append((k + 1) * h)
        ths.append(th)
    return np.array(ts), np.array(ths)


def phone(c, center, w=0.36, h=0.7):
    """A phone seen from the front: a rounded body with a screen and a small camera dot."""
    x, y = center
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.06, color="ink", width=PART,
                   fill=tint("ink", 0.75))
    c.rounded_rect(x - w / 2 + 0.04, y - h / 2 + 0.07, x + w / 2 - 0.04, y + h / 2 - 0.09, 0.02, color=None,
                   fill="white")
    c.circle((x, y + h / 2 - 0.045), 0.015, color=None, fill="ink")


def zip_bag(c, center, w=0.56, h=0.92):
    """A zip bag round the phone, with the zip line at the top."""
    x, y = center
    c.path([(x - w / 2, y + h / 2), (x + w / 2, y + h / 2), (x + w / 2, y - h / 2), (x - w / 2, y - h / 2)],
           color="muted", width=style.CTRL, closed=True)
    c.segment((x - w / 2, y + h / 2 - 0.08), (x + w / 2, y + h / 2 - 0.08), color="muted", width=style.CTRL)

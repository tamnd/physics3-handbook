"""M3, Chapter 1: the shared numbers and drawings of the figures of Constraints and generalized coordinates.

The bead on the hoop has its angle theta from the lowest point, counterclockwise, as in @eq:cns-hoop-xy: the bead is
at (R sin theta, -R cos theta) from the centre. The swing of the opening figure is computed, not measured:
`hoop_swing` integrates theta'' = -(g/R) sin theta with the classical Runge-Kutta method, and `push` gives the push of
the wire from the radial equation, counted positive toward the centre. A figure that uses the series colours of the
forces (ph.FORCES) draws nothing in the accent.
"""

from __future__ import annotations

import math

import numpy as np

from phb.figlib import style, tint
from phb.figlib.physics import PART

G = 9.81                      # m/s^2, the g of the book
BODY = tint("ink", 0.86)      # the light grey fill of a bead, a bob or a block
BEAD = 0.075                  # the radius of a bead in the units of a hoop of radius 1


def on_hoop(theta, r=1.0, centre=(0.0, 0.0)):
    """The point of a hoop of radius r at the angle theta (radians) from the lowest point, counterclockwise."""
    return np.array([centre[0] + r * math.sin(theta), centre[1] - r * math.cos(theta)])


def hoop(c, r=1.0, centre=(0.0, 0.0), stand=True, ground=None):
    """An upright wire hoop, and a short post under it down to the height `ground`."""
    c.circle(centre, r, color="ink", width=style.CURVE)
    if stand:
        y0 = centre[1] - r - 0.3 * r if ground is None else ground
        c.segment((centre[0], centre[1] - r), (centre[0], y0), color="ink", width=PART)
        c.segment((centre[0] - 0.25 * r, y0), (centre[0] + 0.25 * r, y0), color="ink", width=PART)


def bead(c, p, r=BEAD, fill=BODY):
    """A bead threaded on the wire: a small disc with a light fill."""
    c.circle(p, r, color=None, fill=fill)
    c.circle(p, r, color="ink", width=PART)


def hoop_swing(theta0, n, rg=1.0):
    """The angle of a bead let go from rest at theta0 (radians) on a smooth hoop, at n equal steps of time from the
    start to the far turning point -theta0, with time in units of sqrt(R/g). Gives back (t, theta, omega)."""
    def f(y):
        return np.array([y[1], -rg * math.sin(y[0])])

    h = 1e-3
    y = np.array([theta0, 0.0])
    ts, ys = [0.0], [y.copy()]
    t = 0.0
    while True:
        k1 = f(y)
        k2 = f(y + 0.5 * h * k1)
        k3 = f(y + 0.5 * h * k2)
        k4 = f(y + h * k3)
        y2 = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        t += h
        ts.append(t)
        ys.append(y2.copy())
        if y2[1] > 0 and ys[-2][1] <= 0 and t > 0.1:     # the speed passes zero: the far turning point
            break
        y = y2
    ts, ys = np.array(ts), np.array(ys)
    tt = np.linspace(0.0, ts[-1], n)
    return tt, np.interp(tt, ts, ys[:, 0]), np.interp(tt, ts, ys[:, 1])


def push(theta, omega):
    """The push of the wire in units of the weight, toward the centre: R omega^2/g + cos theta, with omega in units
    of sqrt(g/R)."""
    return omega ** 2 + math.cos(theta)


# The bead let go at rest from the top: the push is 2 + 3 cos theta, zero where cos theta = -2/3, 48.2 degrees from the
# top, as @sec:cns-generalized-coordinates says.
assert abs(180 - math.degrees(math.acos(-2 / 3)) - 48.2) < 0.05

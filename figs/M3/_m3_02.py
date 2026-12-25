"""M3, Chapter 2: the shared numbers and drawings of the figures of The Lagrangian.

The double pendulum of rulers is two equal uniform rulers of length l = 0.30 m, the upper one on a nail through its
top end, the lower one on a bolt through the lower end of the upper one. The angles theta_1 and theta_2 are measured
from the downward vertical, counterclockwise, as in @eq:lag-rulers. The runs are computed, not measured: `rulers_run`
integrates @eq:lag-rulers with the classical Runge-Kutta method, and `rulers_energy` gives (K + U)/(m g l) to check it.
"""

from __future__ import annotations

import math

import numpy as np

from phb.figlib import style, tint
from phb.figlib.physics import PART

G = 9.81                      # m/s^2, the g of the book
L = 0.30                      # m, the length of each ruler
BODY = tint("ink", 0.86)      # the light grey fill of a bead, a bob or a block
WIDE = 0.07                   # the width of a ruler, in units of its length


def rulers_rhs(y, k=G / L):
    """The rates of (theta_1, theta_2, omega_1, omega_2) by @eq:lag-rulers, with k = g/l."""
    t1, t2, w1, w2 = y
    d = t1 - t2
    c, s = math.cos(d), math.sin(d)
    r1 = -3 * s * w2 * w2 - 9 * k * math.sin(t1)
    r2 = 3 * s * w1 * w1 - 3 * k * math.sin(t2)
    det = 16 - 9 * c * c
    a1 = (2 * r1 - 3 * c * r2) / det
    a2 = (8 * r2 - 3 * c * r1) / det
    return np.array([w1, w2, a1, a2])


def rulers_run(t1, t2, tmax, h=2e-4, every=10):
    """The run of the rulers from rest at the angles t1 and t2 (radians), up to tmax seconds. Gives back the times
    and the states (theta_1, theta_2, omega_1, omega_2), one row for each `every` steps of h."""
    y = np.array([t1, t2, 0.0, 0.0])
    ts, ys = [0.0], [y.copy()]
    n = int(round(tmax / h))
    for i in range(1, n + 1):
        k1 = rulers_rhs(y)
        k2 = rulers_rhs(y + 0.5 * h * k1)
        k3 = rulers_rhs(y + 0.5 * h * k2)
        k4 = rulers_rhs(y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if i % every == 0:
            ts.append(i * h)
            ys.append(y.copy())
    return np.array(ts), np.array(ys)


def rulers_energy(y, k=G / L):
    """(K + U)/(m g l) of the rulers in the state y, from @eq:lag-rulers-lagrangian."""
    t1, t2, w1, w2 = y
    kin = (2 / 3 * w1 * w1 + w2 * w2 / 6 + 0.5 * math.cos(t1 - t2) * w1 * w2) / k
    return kin - 1.5 * math.cos(t1) - 0.5 * math.cos(t2)


def joints(t1, t2, length=1.0, top=(0.0, 0.0)):
    """The nail, the bolt and the lower end of the rulers at the angles t1 and t2."""
    o = np.array(top, dtype=float)
    b = o + length * np.array([math.sin(t1), -math.cos(t1)])
    e = b + length * np.array([math.sin(t2), -math.cos(t2)])
    return o, b, e


def ruler(c, p, q, wide=WIDE, fill=BODY, color="ink", width=PART):
    """A ruler from p to q: a thin rectangle of width `wide` (units of the drawing) with a light fill."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.hypot(*(q - p))
    n = np.array([-u[1], u[0]]) * wide / 2
    pts = [p + n, q + n, q - n, p - n]
    if fill:
        c.polygon(pts, fill=fill, color=None)
    if color:
        c.polygon(pts, color=color, width=width)


def pin(c, p, r=0.022):
    """A nail or a bolt: a small white disc with an ink rim."""
    c.circle(p, r, color="ink", width=style.CTRL, fill="white")


def rulers(c, t1, t2, length=1.0, top=(0.0, 0.0), **kw):
    """The double pendulum of rulers at the angles t1 and t2, with the nail and the bolt."""
    o, b, e = joints(t1, t2, length, top)
    ruler(c, o, b, **kw)
    ruler(c, b, e, **kw)
    pin(c, o)
    pin(c, b)
    return o, b, e


# The two modes of @ex:lag-ruler-modes: 7 lambda^2 - 42 lambda + 27 = 0, with omega^2 = lambda g/l.
LAMBDAS = (3 - 6 / math.sqrt(7), 3 + 6 / math.sqrt(7))
SHAPES = tuple(3 * lam / (3 - 2 * lam) for lam in LAMBDAS)
assert all(abs(7 * lam * lam - 42 * lam + 27) < 1e-9 for lam in LAMBDAS)
assert abs(math.sqrt(LAMBDAS[0] * G / L) - 4.89) < 0.005 and abs(math.sqrt(LAMBDAS[1] * G / L) - 13.12) < 0.01
assert abs(SHAPES[0] - 1.43) < 0.005 and abs(SHAPES[1] + 2.10) < 0.005

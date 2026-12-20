"""M2, Chapter 6: the shared numbers, models and drawings of the figures of The wave equation.

The colours follow the house style of the volume (docs/plan/volumes/M2.md, section 3): a wave at one time in ink, the
same wave a little later in grey; the first series colour for a second curve that must stand apart. A figure that uses
the series colours draws nothing in the accent.

The chain is computed by the method of the chain simulation: the equations m y_j'' = kappa (y_{j+1} - 2 y_j + y_{j-1})
of N beads with fixed ends, stepped by the velocity Verlet method with a time step far below the period of the fastest
mode. Every number that the text prints is asserted at the end of this file.
"""

from __future__ import annotations

import math

import numpy as np

from phb.figlib import tint

G = 9.81  # m/s^2, \const{g} of the book

INK, LATER = "ink", "muted"            # a wave at one time, and the same wave a little later
S1, S2, S3 = "series1", "series2", "series3"
BODY = tint("ink", 0.86)               # the light grey fill of a block or a bead

# ex:weq-guitar: a plain steel guitar string.
RHO_STEEL = 7.85e3      # kg/m^3
D_GUITAR = 0.30e-3      # m, the diameter
FT_GUITAR = 70.0        # N
MU_GUITAR = RHO_STEEL * math.pi * D_GUITAR ** 2 / 4
V_GUITAR = math.sqrt(FT_GUITAR / MU_GUITAR)
L_GUITAR = 0.65         # m, a common length of the vibrating part
Y_STEEL = 200e9         # Pa, Young's modulus of steel
EA_GUITAR = Y_STEEL * math.pi * D_GUITAR ** 2 / 4

# ex:weq-rope-tension: a heavy rope; and the lab rope of the next part.
MU_HEAVY = 0.20         # kg/m
MU_LAB = 0.080          # kg/m

# The soft spring (a long slinky) of sec:weq-string and ex:weq-slinky-wave.
M_SOFT, KS_SOFT, L_SOFT = 0.20, 1.0, 4.0     # kg, N/m (of the whole spring), m (stretched length)
V_SOFT = L_SOFT * math.sqrt(KS_SOFT / M_SOFT)


def gauss(x, w=1.0):
    """A smooth pulse of height 1 and half-width about w."""
    x = np.asarray(x, float)
    return np.exp(-(x / w) ** 2)


def tri(x, h=1.0, b=1.0):
    """The triangular pluck: height h at x = 0, zero for |x| >= b."""
    x = np.asarray(x, float)
    return h * np.clip(1 - np.abs(x) / b, 0, None)


def pluck(x, t, h=1.0, b=1.0, v=1.0):
    """d'Alembert's solution for the triangular pluck released from rest: two halves that move apart."""
    return 0.5 * (tri(x - v * t, h, b) + tri(x + v * t, h, b))


def hit(x, t, u=1.0, c=1.0, v=1.0):
    """d'Alembert's solution for a straight string at rest whose part |x| < c is given the speed u at t = 0:
    (1/2v) times the integral of the initial velocity from x - vt to x + vt."""
    x = np.asarray(x, float)
    lo = np.maximum(x - v * t, -c)
    hi = np.minimum(x + v * t, c)
    return u * np.clip(hi - lo, 0, None) / (2 * v)


def chain_omega(k, a, v=1.0):
    """The dispersion relation of the chain with spacing a whose long waves move at v: (2v/a) |sin(ka/2)|."""
    return 2 * v / a * np.abs(np.sin(np.asarray(k, float) * a / 2))


def chain_pulse(n_per_w, travel, w=1.0, v=1.0, length=None):
    """A Gaussian pulse of half-width w sent to +x on a chain with n_per_w beads per w, whose long waves move at v.

    Returns (x, y) of the beads after the time travel/v. The chain runs from -4w to travel + 6w with fixed ends, far
    enough that the ends play no part. At t = 0 each bead has y = gauss(x) and the velocity -v gauss'(x), the start of
    a pulse that moves to +x only."""
    a = w / n_per_w
    x0, x1 = -4 * w, travel + 6 * w if length is None else length
    x = np.arange(x0, x1 + a / 2, a)
    y = np.exp(-(x / w) ** 2)
    vel = v * 2 * x / w ** 2 * y                    # -v dy/dx
    w2 = (v / a) ** 2                               # kappa/m = v^2/a^2
    dt = 0.1 * a / v
    steps = int(round(travel / v / dt))
    dt = travel / v / steps

    def acc(y):
        f = np.zeros_like(y)
        f[1:-1] = w2 * (y[2:] - 2 * y[1:-1] + y[:-2])
        return f

    ac = acc(y)
    for _ in range(steps):
        vel += 0.5 * dt * ac
        y += dt * vel
        y[0] = y[-1] = 0.0
        ac = acc(y)
        vel += 0.5 * dt * ac
    return x, y


# The numbers of the text.
assert abs(MU_GUITAR - 5.55e-4) < 0.005e-4                     # ex:weq-guitar
assert abs(V_GUITAR - 355) < 0.5
assert abs(MU_HEAVY * 10.0 ** 2 - 20.0) < 1e-9                 # ex:weq-rope-tension
assert abs(V_SOFT - 8.94) < 0.005                              # the soft spring
assert abs(math.sqrt(Y_STEEL / RHO_STEEL) - 5050) < 5          # a steel rod
_ka = 2 * math.pi / 10                                         # the chain at lambda = 10 a
assert abs((1 - math.sin(_ka / 2) / (_ka / 2)) - 0.0164) < 0.0001
assert abs(_ka ** 2 / 24 - 0.0164) < 0.0001

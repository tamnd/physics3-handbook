"""E1, Chapter 13: the shared physics and drawings of the figures of Electromagnetic waves.

The waves are computed, not drawn by hand. `sine` gives the fields of the plane wave E_x = E0 cos(kz - wt),
B_y = (E0/c) cos(kz - wt). `yee` steps the two curl equations dE_x/dt = -(1/(mu0 eps)) dB_y/dz and
dB_y/dt = -dE_x/dz on a grid with the method of Yee (yee1966), in units with c = 1 and a cell of length 1: E at
the whole cells, B at the half cells, half a time step apart. The house style of the volume (docs/plan/volumes/E1.md,
section 3.7): E in ink, B in the accent, a field into the page as a cross in a circle and out of the page as a dot
in a circle (the helpers of _e1_07). In this chapter the Poynting vector S is drawn in ink at the width of a
curve, thicker than E, since a figure may not mix the accent with the series colours.
"""

from __future__ import annotations

import math

import numpy as np

from phb.figlib import style
from _e1_07 import crosses, dots, into, outof  # noqa: F401  (shared marks of the volume)

C = 299792458.0                 # m/s, exact (constants.yaml)
EPS0 = 8.8541878188e-12         # F/m (constants.yaml, CODATA 2022)
MU0 = 1.25663706127e-6          # N/A^2 (constants.yaml, CODATA 2022)
S_COLOR = "ink"                 # the Poynting vector: ink, drawn thicker (S_WIDTH); the accent is B
S_WIDTH = style.CURVE

assert abs(1 / math.sqrt(MU0 * EPS0) - C) < 1.0


def sine(z, t, k=2 * math.pi, w=2 * math.pi, e0=1.0):
    """The fields (E_x, c B_y) of a sine wave along +z at the points z and the time t (units with c = w/k)."""
    ph = k * np.asarray(z, float) - w * t
    return e0 * np.cos(ph), e0 * np.cos(ph)


def yee(n=900, eps_r=None, pulse=lambda s: np.exp(-(s / 12.0) ** 2), z0=150.0, courant=0.5, times=(0,)):
    """Step the 1D Maxwell equations with the method of Yee. eps_r(i) is the relative permittivity of cell i. The
    start is a pulse that moves along +z: E_x(z, 0) = pulse(z - z0), B_y = E_x (c = 1), with B taken half a step
    later. Returns {t: E_x array} for the step numbers in `times` (time = step * courant)."""
    z = np.arange(n, dtype=float)
    er = np.ones(n) if eps_r is None else np.array([eps_r(i) for i in range(n)], float)
    s = courant
    ex = pulse(z - z0)
    by = pulse(z[:-1] + 0.5 - z0 - 0.5 * s)      # B at the half cells, at the time s/2
    out = {}
    for step in range(max(times) + 1):
        if step in times:
            out[step] = ex.copy()
        # E at the inner cells from the change of B across each cell; the two ends stay at zero
        ex[1:-1] -= s / er[1:-1] * (by[1:] - by[:-1])
        by -= s * (ex[1:] - ex[:-1])
    return z, out


def arrow_field(c, p, v, color="ink", width=style.VECTOR, tip=0.02):
    """An arrow for a field value v from the point p, left out when it is too short to show."""
    p = np.asarray(p, float)
    v = np.asarray(v, float)
    if np.hypot(*v[:2]) < tip:
        return
    c.arrow(p, p + v, color=color, width=width)


def mark(c, p, sign, r, color="accent", width=style.VECTOR):
    """A field across the page at p: a dot in a circle for sign > 0 (out of the page), a cross for sign < 0."""
    if sign > 0:
        outof(c, p, r=r, color=color, width=width)
    elif sign < 0:
        into(c, p, r=r, color=color, width=width)

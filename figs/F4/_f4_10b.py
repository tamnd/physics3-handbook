"""Shared numbers of F4, Chapter 10, part 2: spherical Bessel functions, the modes of a ball of air, the Airy pattern
and the energies of the modes of a drum head after a strike.

sj(l, x)          j_l(x) = (1/2) integral over t in [-1, 1] of P_l(t) cos(x t - l pi/2), by Gauss-Legendre on 96 nodes;
                  exact to about 1e-14 for x below 60, and stable at small x, where upward recurrence is not.
sjd(l, x)         the derivative j_l'(x) = (l/x) j_l(x) - j_{l+1}(x), and -j_1(x) at l = 0.
dzero(l, k)       the k-th zero of j_l' above x = 0, by bisection on a fine grid (for l = 0 the trivial zero at 0 is
                  skipped).
airy(v)           the Airy brightness (2 J_1(v)/v)^2, equal to 1 at v = 0.
energy(n, k, r0)  the energy a sharp strike at the radius r0 (rim = 1) gives the drum mode (n, k), up to a common
                  factor: J_n(j r0)^2/(eps J_{n+1}(j)^2) with eps = 2 for n = 0 and 1 otherwise.
xaxis(...)        an x axis alone, with arrow, ticks, numbers and the name of the quantity, for plots with no y axis.
"""

import math

import numpy as np
from _f4_10 import jn, zero

from phb.figlib import style
from phb.figlib.physics import quantity

T, W = np.polynomial.legendre.leggauss(96)


def _leg(l, t):
    p0, p1 = np.ones_like(t), t
    if l == 0:
        return p0
    for m in range(1, l):
        p0, p1 = p1, ((2 * m + 1) * t * p1 - m * p0) / (m + 1)
    return p1


def sj(l, x):
    x = np.asarray(x, dtype=float)
    v = 0.5 * (np.cos(np.multiply.outer(x, T) - l * math.pi / 2) * (W * _leg(l, T))).sum(axis=-1)
    return v if x.shape else float(v)


def sjd(l, x):
    x = np.asarray(x, dtype=float)
    if l == 0:
        return -sj(1, x)
    return l / x * sj(l, x) - sj(l + 1, x)


def _dzeros(l, kmax):
    xs = np.linspace(0.05, 4.0 * kmax + l + 4, 3000 * kmax)
    ys = sjd(l, xs)
    out = []
    for i in range(len(xs) - 1):
        if ys[i] * ys[i + 1] < 0:
            a, b, fa = xs[i], xs[i + 1], ys[i]
            for _ in range(60):
                m = 0.5 * (a + b)
                fm = sjd(l, m)
                if (fm < 0) == (fa < 0):
                    a, fa = m, fm
                else:
                    b = m
            out.append(0.5 * (a + b))
            if len(out) == kmax:
                break
    return out


DZEROS = {l: _dzeros(l, 3) for l in range(0, 5)}
assert abs(sj(0, 2.0) - math.sin(2.0) / 2.0) < 1e-13
assert abs(sj(1, 2.0) - (math.sin(2.0) / 4.0 - math.cos(2.0) / 2.0)) < 1e-13
assert [round(DZEROS[l][0], 4) for l in range(5)] == [4.4934, 2.0816, 3.3421, 4.5141, 5.6467]


def dzero(l, k):
    return DZEROS[l][k - 1]


def airy(v):
    v = np.asarray(v, dtype=float)
    safe = np.where(np.abs(v) < 1e-9, 1.0, v)
    out = np.where(np.abs(v) < 1e-9, 1.0, (2 * jn(1, safe) / safe) ** 2)
    return out if v.shape else float(out)


def energy(n, k, r0):
    j = zero(n, k)
    return float(jn(n, j * r0)) ** 2 / ((2 if n == 0 else 1) * float(jn(n + 1, j)) ** 2)


def xaxis(c, f, x0, x1, ticks, name="", unit="", y=0.0, labels=None, over=0.2):
    """An x axis from x0 to x1 at height y of the frame f, with an arrow, ticks and numbers below."""
    c.path([f(x0, y), f(x1, y) + (over, 0)], color="ink", width=style.AXIS, arrow="->")
    for i, t in enumerate(ticks):
        c.tick(f(t, y), (0, 1))
        c.label(f(t, y), labels[i] if labels else f"{t:g}", pos="below", size="footnotesize", gap=2.6, tick=True)
    if name:
        c.label(f(x1, y) + (over, 0), quantity(name, unit), pos="right", gap=3)

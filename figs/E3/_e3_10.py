"""E3, Chapter 10: the shared models and numbers of the figures of diffraction (the writer's calc10.py, here on
numpy arrays where a figure needs a curve). No scipy.

- LAM = 650 nm, the red laser pointer of the chapter.
- sinc(b) = sin(b)/b with sinc(0) = 1, and sinc2(b) = sinc(b)^2: the single-slit pattern I/I_0 = (sin beta /
  beta)^2 of eq:dif-slit, with beta = pi a sin(theta) / lambda.
- root(f, a, b): a root of f between a and b by bisection (200 halvings), as calc10.py finds it.
- side_maxima(n): the first n tops of the side bands of a slit, beta_m/pi, from tan(beta) = beta between m pi and
  (m + 1/2) pi; the first two are 1.4303 and 2.4590 with the heights 0.0472 and 0.0165 (asserted).
- j1(x): the Bessel function J_1 by its series sum_k (-1)^k (x/2)^(2k+1) / (k! (k+1)!), 60 terms, each term from
  the one before (good to 1e-12 for |x| < 15); airy(u) = (2 J_1(u)/u)^2, the Airy pattern, 1 at u = 0. The first
  zero of J_1 is at u = 3.8317 (asserted).
- slit_fresnel(X, b, lam, L, n): the irradiance at the distance X from the axis on a screen at L behind a long slit
  of half-width b lit straight on, from the Fresnel form of eq:dif-huygens-fresnel,
      E(X) proportional to integral_{-b}^{b} exp(-i pi (X - x')^2 / (lambda L)) dx',
  summed by Simpson's rule on n + 1 points (n even) across the slit, and given in units of the irradiance with no
  screen: |integral|^2 / (lambda L), since the same integral over the whole line has |.|^2 = lambda L. A doubled
  n changes the result by less than 1e-6 for the slits of the figures (asserted in e3-10-fresnel-number).
- fresnel(w): the Fresnel integrals C(w), S(w) of sec:dif-fresnel (the table of _e3_01, a trapezoid sum with the
  step 5e-5 for |w| <= 10). They tend to 1/2: at w = 10 they agree with the asymptotic forms
  1/2 + sin(pi w^2/2)/(pi w) and 1/2 - cos(pi w^2/2)/(pi w) to 2e-4 (asserted).
- edge_w(w0): the straight edge of eq:dif-edge, I/I_A = (1/2){[1/2 - C(w0)]^2 + [1/2 - S(w0)]^2}, with the
  strips open from w0 on; 1/4 at w0 = 0 (asserted).
- hole_axis(nf): the irradiance on the axis of a round hole of nf zones, eq:dif-axis, 4 sin^2(pi nf/2).
- zone_plate(u, zones): the irradiance on the axis of a zone plate with the even zones black, at the distance
  L = f/u: |sum over odd n of [exp(-i pi (n - 1) u) - exp(-i pi n u)]|^2, in units of the open beam.
"""

from __future__ import annotations

import math

import numpy as np

from _e3_01 import fresnel  # noqa: F401
from _e3_07 import W  # noqa: F401

LAM = 650e-9


def sinc(b):
    """sin(b)/b, 1 at b = 0, for a number or an array."""
    b = np.asarray(b, float)
    out = np.ones_like(b)
    nz = np.abs(b) > 1e-12
    out[nz] = np.sin(b[nz]) / b[nz]
    return out if out.ndim else float(out)


def sinc2(b):
    return sinc(b) ** 2


def root(f, a, b):
    """A root of f in [a, b], where f changes sign, by bisection."""
    for _ in range(200):
        m = (a + b) / 2
        if f(a) * f(m) <= 0:
            b = m
        else:
            a = m
    return (a + b) / 2


def side_maxima(n=2):
    """beta/pi of the first n tops of the side bands of a slit, the roots of tan(beta) = beta."""
    return [root(lambda b: math.tan(b) - b, m * math.pi + 0.1, (m + 0.5) * math.pi - 1e-9) / math.pi
            for m in range(1, n + 1)]


def j1(x, terms=60):
    """J_1(x) by its power series, for a number or an array."""
    x = np.asarray(x, float)
    q = -(x / 2) ** 2
    t = x / 2
    s = t.copy()
    for k in range(terms - 1):
        t = t * q / ((k + 1) * (k + 2))
        s = s + t
    return s if s.ndim else float(s)


def airy(u):
    """(2 J_1(u)/u)^2, 1 at u = 0."""
    u = np.asarray(u, float)
    out = np.ones_like(u)
    nz = np.abs(u) > 1e-12
    out[nz] = (2 * j1(u[nz]) / u[nz]) ** 2
    return out if out.ndim else float(out)


def slit_fresnel(X, b, lam, L, n=4000):
    """The irradiance at X (m, a number or an array) behind a slit of half-width b (m) at the distance L (m), in units
    of the irradiance with no screen, by Simpson's rule on n + 1 points across the slit."""
    X = np.atleast_1d(np.asarray(X, float))
    xs = np.linspace(-b, b, n + 1)
    w = np.ones(n + 1)
    w[1:-1:2], w[2:-1:2] = 4.0, 2.0
    k = math.pi / (lam * L)
    out = np.empty(len(X))
    for i0 in range(0, len(X), 200):
        Xb = X[i0:i0 + 200, None]
        s = (np.exp(-1j * k * (Xb - xs[None, :]) ** 2) * w).sum(axis=1) * (2 * b / n) / 3
        out[i0:i0 + 200] = np.abs(s) ** 2 / (lam * L)
    return out


_SM = side_maxima(3)
assert [round(x, 4) for x in _SM[:2]] == [1.4303, 2.4590]
assert [round(sinc2(math.pi * x), 4) for x in _SM[:2]] == [0.0472, 0.0165]
assert round(root(j1, 3.0, 4.5), 4) == 3.8317
assert abs(airy(1e-6) - 1) < 1e-9 and abs(sinc(0.0) - 1) < 1e-15


def edge_w(w0):
    """I/I_A behind a straight edge with the strips open from w0 on, eq:dif-edge."""
    cc, ss = fresnel(w0)
    return 0.5 * ((0.5 - cc) ** 2 + (0.5 - ss) ** 2)


def hole_axis(nf):
    return 4 * np.sin(np.pi * np.asarray(nf, float) / 2) ** 2


def zone_plate(u, zones=20):
    """I/I_A on the axis of a zone plate of `zones` zones, even ones black, at L = f/u (u a number or an array)."""
    u = np.asarray(u, float)
    e = np.zeros(u.shape, complex)
    for n in range(1, zones + 1, 2):
        e = e + np.exp(-1j * np.pi * (n - 1) * u) - np.exp(-1j * np.pi * n * u)
    out = np.abs(e) ** 2
    return out if out.ndim else float(out)


_C10, _S10 = fresnel(10.0)
assert abs(_C10 - (0.5 + math.sin(50 * math.pi) / (10 * math.pi))) < 2e-4
assert abs(_S10 - (0.5 - math.cos(50 * math.pi) / (10 * math.pi))) < 2e-4
assert abs(edge_w(0.0) - 0.25) < 1e-12
assert abs(zone_plate(1.0) - 400) < 1e-6 and abs(zone_plate(3.0) - 400) < 1e-6 and zone_plate(2.0) < 1e-12

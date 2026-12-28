"""E3, Chapter 10: the shared models of the figures of helper B (the rectangle, the circular aperture, the exercises).

- j1(x): the Bessel function J1 by its integral J1(x) = (1/pi) int_0^pi cos(t - x sin t) dt, summed by the midpoint
  rule on 400 points (the integrand is smooth and periodic, so the sum converges fast); it agrees with the series
  sum_k (-1)^k (x/2)^(2k+1) / (k! (k+1)!) of calc10.py to 1e-12 for x up to 12 (asserted). Works on arrays.
- airy(u) = [2 J1(u) / u]^2 with airy(0) = 1 (eq:dif-airy); sinc2(b) = (sin b / b)^2 (eq:dif-slit).
- root(f, a, b): bisection, as calc10.py. The zeros of J1 at 3.8317, 7.0156, 10.1735 (divided by pi: 1.2197, 2.2331,
  3.2383), the tops of the first two rings, 0.01750 and 0.00416, and the tops of the side bands of a slit, where
  tan b = b, at b / pi = 1.4303 and 2.4590 with 0.0472 and 0.0165, are asserted here.
- logshade(v, lo): the grey of the logarithmic shading, from black at v = lo to white at v = 1, in 16 steps
  (no gamma: the steps are equal in log v).
- radial(c, prof, half, k, rmax): paint a pattern that depends only on the radius, prof(r) giving the colour, as discs
  from the outside in, cut to the square of half side `half` (k drawing units per unit of r).
- simpson(n): the nodes in [0, 1] and the weights of Simpson's rule on n points (n odd), to scale to any interval.
- j0(x): the Bessel function J0 by its integral J0(x) = (1/pi) int_0^pi cos(x sin t) dt, the midpoint rule on 160
  points (exact to 1e-12 for x up to 60: it agrees there with the series, asserted at small x, and its zeros 2.4048
  and 5.5201 are asserted). Works on arrays.
- band(c, f, ys, values, y0, y1, shade): a pattern along one direction as a horizontal band from y0 to y1 of the frame
  f, one cell per sample, cells of one shade merged, on a black ground.
"""

from __future__ import annotations

import math

import numpy as np

from _e3_07 import hexcol
from _e3_09b import W, ray  # noqa: F401

_T = (np.arange(400) + 0.5) * math.pi / 400


def j1(x):
    x = np.asarray(x, float)
    return np.cos(_T - np.multiply.outer(x, np.sin(_T))).mean(axis=-1)


def _j1_series(x, n=60):
    return sum((-1) ** k * (x / 2) ** (2 * k + 1) / (math.factorial(k) * math.factorial(k + 1)) for k in range(n))


assert all(abs(float(j1(x)) - _j1_series(x)) < 1e-12 for x in (0.3, 1.0, 3.8317, 7.0, 10.17, 12.0))


def airy(u):
    u = np.asarray(u, float)
    safe = np.where(np.abs(u) < 1e-9, 1.0, u)
    return np.where(np.abs(u) < 1e-9, 1.0, (2 * j1(safe) / safe) ** 2)


def sinc2(b):
    return np.sinc(np.asarray(b, float) / math.pi) ** 2


def root(f, a, b):
    for _ in range(200):
        m = 0.5 * (a + b)
        if f(a) * f(m) <= 0:
            b = m
        else:
            a = m
    return 0.5 * (a + b)


J1_ZEROS = [root(lambda x: float(j1(x)), a, b) for a, b in ((3.0, 4.5), (6.5, 7.5), (9.5, 10.5))]
assert [round(z, 4) for z in J1_ZEROS] == [3.8317, 7.0156, 10.1735]
assert [round(z / math.pi, 4) for z in J1_ZEROS] == [1.2197, 2.2331, 3.2383]


def _dairy(u):
    return float(airy(u + 1e-6) - airy(u - 1e-6))


RING_U = [root(_dairy, 4.5, 6.5), root(_dairy, 7.5, 9.5)]
RING_TOP = [float(airy(u)) for u in RING_U]
assert [round(v, 5) for v in RING_TOP] == [0.01750, 0.00416]

SIDE_B = [root(lambda b: math.tan(b) - b, (m + 0.02) * math.pi, (m + 0.5 - 1e-9) * math.pi) for m in (1, 2)]
assert [round(b / math.pi, 4) for b in SIDE_B] == [1.4303, 2.4590]
assert [round(float(sinc2(b)), 4) for b in SIDE_B] == [0.0472, 0.0165]


def logshade(v, lo=1e-4):
    if v <= lo:
        return "#000000"
    s = min(15, int(16 * math.log10(v / lo) / -math.log10(lo)))
    g = s / 15
    return hexcol((g, g, g))


def radial(c, prof, half, k, rmax, step):
    """Discs of the colours prof(r) for r up to rmax, in steps `step` (a function of r), cut to the square."""
    rs = [0.0]
    while rs[-1] < rmax:
        rs.append(min(rmax, rs[-1] + step(rs[-1])))
    bands = []
    for r0, r1 in zip(rs[:-1], rs[1:]):
        col = prof(0.5 * (r0 + r1))
        if bands and bands[-1][1] == col:
            bands[-1] = (r1, col)
        else:
            bands.append((r1, col))
    h = half * k
    for r, col in reversed(bands):
        r *= k
        if r <= h:
            c.circle((0, 0), r, color=None, fill=col)
            continue
        pts = []
        for t in np.linspace(0, 2 * math.pi, 360, endpoint=False):
            p = (min(h, max(-h, r * math.cos(t))), min(h, max(-h, r * math.sin(t))))
            if not pts or abs(p[0] - pts[-1][0]) > 1e-9 or abs(p[1] - pts[-1][1]) > 1e-9:
                pts.append(p)
        n = len(pts)

        def inner(i):
            a, b, q = pts[i - 1], pts[i], pts[(i + 1) % n]
            return any(abs(abs(b[j]) - h) < 1e-9 and abs(a[j] - b[j]) < 1e-9 and abs(q[j] - b[j]) < 1e-9
                       for j in (0, 1))
        c.polygon([pts[i] for i in range(n) if not inner(i)], fill=col, color=None)
    return len(bands)


def simpson(n):
    assert n % 2 == 1
    w = np.ones(n)
    w[1:-1:2], w[2:-1:2] = 4.0, 2.0
    return np.linspace(0.0, 1.0, n), w / (3.0 * (n - 1))


_T0 = (np.arange(160) + 0.5) * math.pi / 160


def j0(x):
    x = np.asarray(x, float)
    return np.cos(np.multiply.outer(x, np.sin(_T0))).mean(axis=-1)


def _j0_series(x, n=60):
    return sum((-1) ** k * (x / 2) ** (2 * k) / math.factorial(k) ** 2 for k in range(n))


assert all(abs(float(j0(x)) - _j0_series(x)) < 1e-12 for x in (0.3, 1.0, 2.4, 7.0, 12.0))
assert [round(root(lambda x: float(j0(x)), a, b), 4) for a, b in ((2.0, 3.0), (5.0, 6.0))] == [2.4048, 5.5201]
_xs, _ws = simpson(101)
assert abs(float(np.sum(_ws * _xs ** 3)) - 0.25) < 1e-12


def band(c, f, xs, values, y0, y1, shade):
    """Cells centred on the samples xs (evenly spaced), each shaded by shade(value), from y0 to y1 of the frame f.
    Each cell reaches a quarter cell into the next one to the right, drawn later, so that no seam of the black ground
    shows."""
    dx = xs[1] - xs[0]
    c.polygon([f(xs[0] - dx / 2, y0), f(xs[-1] + dx / 2, y0), f(xs[-1] + dx / 2, y1), f(xs[0] - dx / 2, y1)],
              fill="#000000", color=None)
    runs = []
    for i, v in enumerate(values):
        col = shade(float(v))
        if runs and runs[-1][2] == col:
            runs[-1][1] = i
        else:
            runs.append([i, i, col])
    for i0, i1, col in runs:
        if col == "#000000":
            continue
        a, b = xs[i0] - dx / 2, min(xs[-1] + dx / 2, xs[i1] + 0.75 * dx)
        c.polygon([f(a, y0), f(b, y0), f(b, y1), f(a, y1)], fill=col, color=None)
    return len(runs)

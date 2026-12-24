"""Shared numbers of F4, Chapter 10: Bessel functions, their zeros and the modes of a drum head.

jn(n, x)          J_n(x) for a whole order n, by Bessel's integral, the mean over tau in [0, 2 pi) of cos(n tau - x sin tau)
                  on 256 equal steps; the sum is exact to about 1e-15 for x below 100.
y0(x)             Y_0(x) by its series, (2/pi)(ln(x/2) + gamma) J_0(x) + (2/pi) sum (-1)^(k+1) H_k (x/2)^(2k)/(k!)^2,
                  for 0 < x <= 20.
far(n, x)         the far form sqrt(2/(pi x)) cos(x - n pi/2 - pi/4).
zero(n, k)        the k-th positive zero j_{n,k} of J_n, by bisection on a fine grid.
mode(n, k, r, ph) the drum mode J_n(j_{n,k} r) cos(n ph) on the unit disc.
patches(n, k)     the sign patches of a mode on the unit disc as polygons, each with its sign: annular sectors between
                  the nodal circles r = j_{n,i}/j_{n,k} and the nodal diameters ph = pi/(2n) + m pi/n.
"""

import math

import numpy as np

TAU = np.linspace(0.0, 2 * math.pi, 256, endpoint=False)
EULER = 0.5772156649015329


def jn(n, x):
    x = np.asarray(x, dtype=float)
    v = np.cos(n * TAU[None, :] - x.reshape(-1, 1) * np.sin(TAU)[None, :]).mean(axis=1)
    return v.reshape(x.shape) if x.shape else float(v[0])


def y0(x):
    x = np.asarray(x, dtype=float)
    q = (x / 2) ** 2
    s, t, h = np.zeros_like(x), np.ones_like(x), 0.0
    for k in range(1, 90):
        h += 1.0 / k
        t = -t * q / (k * k)
        s = s - t * h
    v = 2 / math.pi * ((np.log(x / 2) + EULER) * jn(0, x) + s)
    return v if x.shape else float(v)


def far(n, x):
    x = np.asarray(x, dtype=float)
    return np.sqrt(2 / (math.pi * x)) * np.cos(x - n * math.pi / 2 - math.pi / 4)


def _zeros(n, kmax):
    xs = np.linspace(0.5, 4.0 * kmax + 2 * n + 4, 4000 * kmax)
    ys = jn(n, xs)
    out = []
    for i in range(len(xs) - 1):
        if ys[i] * ys[i + 1] < 0:
            a, b, fa = xs[i], xs[i + 1], ys[i]
            for _ in range(60):
                m = 0.5 * (a + b)
                fm = jn(n, m)
                if (fm < 0) == (fa < 0):
                    a, fa = m, fm
                else:
                    b = m
            out.append(0.5 * (a + b))
            if len(out) == kmax:
                break
    return out


ZEROS = {n: _zeros(n, 5) for n in range(0, 6)}
assert [round(z, 4) for z in ZEROS[0][:4]] == [2.4048, 5.5201, 8.6537, 11.7915]
assert [round(z, 4) for z in ZEROS[1][:3]] == [3.8317, 7.0156, 10.1735]
assert [round(ZEROS[n][0], 4) for n in (2, 3, 4, 5)] == [5.1356, 6.3802, 7.5883, 8.7715]


def zero(n, k):
    return ZEROS[n][k - 1]


def mode(n, k, r, ph):
    return jn(n, zero(n, k) * np.asarray(r, float)) * np.cos(n * np.asarray(ph, float))


def patches(n, k, steps=72):
    """[(sign, polygon)] on the unit disc for the mode (n, k), with the sign at its crest along ph = 0 positive."""
    radii = [0.0] + [zero(n, i) / zero(n, k) for i in range(1, k)] + [1.0]
    out = []
    if n == 0:
        for i in range(k):
            t = np.linspace(0, 2 * math.pi, steps * 2 + 1)
            outer = np.stack([radii[i + 1] * np.cos(t), radii[i + 1] * np.sin(t)], axis=1)
            inner = np.stack([radii[i] * np.cos(t[::-1]), radii[i] * np.sin(t[::-1])], axis=1)
            out.append(((-1) ** i, np.vstack([outer, inner])))
        return out
    w = math.pi / n
    for m in range(2 * n):
        a0, a1 = m * w - w / 2, m * w + w / 2
        t = np.linspace(a0, a1, max(8, steps // n) + 1)
        for i in range(k):
            outer = np.stack([radii[i + 1] * np.cos(t), radii[i + 1] * np.sin(t)], axis=1)
            inner = np.stack([radii[i] * np.cos(t[::-1]), radii[i] * np.sin(t[::-1])], axis=1)
            out.append(((-1) ** (i + m), np.vstack([outer, inner])))
    return out


def nodal_lines(n, k, steps=144):
    """The nodal circles and diameters of the mode (n, k) on the unit disc, as polylines."""
    lines = []
    for i in range(1, k):
        r = zero(n, i) / zero(n, k)
        t = np.linspace(0, 2 * math.pi, steps + 1)
        lines.append(np.stack([r * np.cos(t), r * np.sin(t)], axis=1))
    for m in range(n):
        a = math.pi / (2 * n) + m * math.pi / n
        lines.append(np.array([[-math.cos(a), -math.sin(a)], [math.cos(a), math.sin(a)]]))
    return lines

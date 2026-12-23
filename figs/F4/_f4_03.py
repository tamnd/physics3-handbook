"""F4, Chapter 3: the shared tools of the figures of The Fourier transform.

- sinc(x): sin(x)/x, with the value 1 at x = 0;
- gauss(x): the bell exp(-x^2/2) of eq:ftr-gaussian in reduced units;
- rect(t, tau): the rectangle of height 1 on |t| < tau/2 (and 1/2 at the edges), zero outside;
- thin(xs, ys, n): at most n points of a sampled curve, evenly picked, so that a long path stays light;
- bracket(f, a, b): the root of f between a and b by bisection, to 1e-13.
"""

from __future__ import annotations

import numpy as np


def sinc(x):
    x = np.asarray(x, float)
    out = np.ones_like(x)
    nz = x != 0
    out[nz] = np.sin(x[nz]) / x[nz]
    return out


def gauss(x):
    return np.exp(-np.asarray(x, float) ** 2 / 2)


def rect(t, tau=1.0):
    t = np.abs(np.asarray(t, float))
    return np.where(t < tau / 2, 1.0, np.where(t == tau / 2, 0.5, 0.0))


def thin(xs, ys, n=1500):
    xs, ys = np.asarray(xs, float), np.asarray(ys, float)
    if len(xs) <= n:
        return xs, ys
    k = np.unique(np.linspace(0, len(xs) - 1, n).astype(int))
    return xs[k], ys[k]


def bracket(f, a, b):
    fa = f(a)
    for _ in range(200):
        m = (a + b) / 2
        fm = f(m)
        if (fm > 0) == (fa > 0):
            a, fa = m, fm
        else:
            b = m
        if b - a < 1e-13:
            break
    return (a + b) / 2

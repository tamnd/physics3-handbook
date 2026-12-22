"""F4, Chapter 4: the shared tools of the figures of The Dirac delta.

- pulse(x, e): the Gaussian pulse of area 1 and width e of eq:dlt-families;
- step(x, e): its running area, the smooth step 1/2 (1 + erf(x/(e sqrt 2)));
- halfsine(t, tau, j): a force shaped as half a sine on 0 < t < tau with the area j, zero outside;
- halfsine_spec(nu, tau): the size of the transform of that force over j, |pi^2 cos(w tau/2)/(pi^2 - (w tau)^2)|,
  with w = 2 pi nu and the limit pi/4 at w tau = pi;
- running(xs, ys): the running area of a sampled curve by the trapezoid rule, from the first sample.
"""

from __future__ import annotations

import math

import numpy as np


def pulse(x, e):
    x = np.asarray(x, float)
    return np.exp(-x ** 2 / (2 * e * e)) / (e * math.sqrt(2 * math.pi))


def step(x, e):
    x = np.asarray(x, float)
    return 0.5 * (1 + np.vectorize(math.erf)(x / (e * math.sqrt(2))))


def halfsine(t, tau, j):
    t = np.asarray(t, float)
    f0 = math.pi * j / (2 * tau)
    return np.where((t > 0) & (t < tau), f0 * np.sin(math.pi * np.clip(t, 0, tau) / tau), 0.0)


def halfsine_spec(nu, tau):
    x = 2 * math.pi * np.asarray(nu, float) * tau
    den = math.pi ** 2 - x ** 2
    near = np.abs(den) < 1e-9
    out = np.abs(math.pi ** 2 * np.cos(x / 2) / np.where(near, 1.0, den))
    return np.where(near, math.pi / 4, out)


def running(xs, ys):
    xs, ys = np.asarray(xs, float), np.asarray(ys, float)
    out = np.zeros_like(ys)
    out[1:] = np.cumsum(0.5 * (ys[1:] + ys[:-1]) * np.diff(xs))
    return out

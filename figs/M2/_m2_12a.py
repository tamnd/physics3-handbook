"""Shared numbers of the index figures of M2 Chapter 12 (lead writer). Drawing units: one wavelength is 1."""

import math

import numpy as np

from phb.figlib import style

D_SRC = 2.0      # distance between the two stones, in wavelengths
Y_LINE = 4.0     # the line across the pond, in wavelengths from the line of the stones
S1 = np.array([-D_SRC / 2, 0.0])
S2 = np.array([D_SRC / 2, 0.0])


def path_diff(x, y):
    """r2 - r1 in wavelengths at the point (x, y)."""
    return math.hypot(x - S2[0], y - S2[1]) - math.hypot(x - S1[0], y - S1[1])


def amplitude(x, y=Y_LINE):
    """The amplitude of the sum of two equal waves in phase, in units of one wave: 2|cos(pi Delta/lambda)|."""
    return 2 * abs(math.cos(math.pi * path_diff(x, y)))


def hyperbola(delta, y0, y1, n=200):
    """The points with r2 - r1 = delta (wavelengths), for y0 <= y <= y1. Foci S1, S2."""
    a = abs(delta) / 2
    c = D_SRC / 2
    b = math.sqrt(c * c - a * a)
    side = -1 if delta > 0 else 1
    ys = np.linspace(y0, y1, n)
    xs = side * a * np.sqrt(1 + (ys / b) ** 2)
    return np.stack([xs, ys], axis=1)


def speaker(c, p, size=0.5, color="ink"):
    """A small loudspeaker seen from above at p, facing +y: a box and a cone."""
    x, y = float(p[0]), float(p[1])
    w, h = size, 0.45 * size
    c.polygon([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2, y), (x - w / 2, y)], color=color,
              width=style.VECTOR)
    c.polygon([(x - 0.3 * w, y), (x + 0.3 * w, y), (x + 0.55 * w, y + 0.45 * h), (x - 0.55 * w, y + 0.45 * h)],
              color=color, width=style.VECTOR)

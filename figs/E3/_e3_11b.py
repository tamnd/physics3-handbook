"""Helpers of the chapter 11 figures drawn by helper B (convolution, n-slits, gaussian, mesh and the exercises).

sinc(b) is the signed sin(b) / b (1 at b = 0), sinc2 its square. nslit(n, d, fx) is the factor of n slits with their
centres d apart, [sin(n pi d fx) / (n sin(pi d fx))]^2, which is 1 at the orders fx = m / d. shade_grid() shades a
plane by cells, as the far pattern of e3-10-rectangle; spot() draws one round dot; key() draws a short key of line
samples with their names.
"""

from __future__ import annotations

import math

import numpy as np

from _e3_07 import hexcol  # noqa: F401
from _e3_10b import W, logshade, sinc2  # noqa: F401
from phb.figlib import style


def sinc(b):
    """sin(b) / b, with the value 1 at b = 0."""
    return np.sinc(np.asarray(b, float) / math.pi)


def nslit(n, d, fx):
    """The factor [sin(n pi d fx) / (n sin(pi d fx))]^2 of n slits d apart, 1 at the orders."""
    fx = np.asarray(fx, float)
    s = np.sin(math.pi * d * fx)
    near = np.abs(s) < 1e-9
    return np.where(near, 1.0, (np.sin(n * math.pi * d * fx) / (n * np.where(near, 1.0, s))) ** 2)


def shade_grid(c, f, xs, ys, vals, shade):
    """Cells centred on the samples xs and ys (both evenly spaced), the cell (i, j) shaded by shade(vals[j, i]), over
    one black ground. Cells of one row and one shade are merged. Each cell reaches a quarter cell into the next one up
    and to the right, which is drawn later, so that no seam of the black ground shows. Gives back the number of
    polygons."""
    dx, dy = xs[1] - xs[0], ys[1] - ys[0]
    x0, x1 = xs[0] - dx / 2, xs[-1] + dx / 2
    y0, y1 = ys[0] - dy / 2, ys[-1] + dy / 2
    c.polygon([f(x0, y0), f(x1, y0), f(x1, y1), f(x0, y1)], fill="#000000", color=None)
    n = 0
    for j, y in enumerate(ys):
        runs = []
        for i in range(len(xs)):
            col = shade(float(vals[j, i]))
            if runs and runs[-1][2] == col:
                runs[-1][1] = i
            else:
                runs.append([i, i, col])
        for i0, i1, col in runs:
            if col == "#000000":
                continue
            a, b = xs[i0] - dx / 2, min(x1, xs[i1] + 0.75 * dx)
            p, q = y - dy / 2, min(y1, y + 0.75 * dy)
            c.polygon([f(a, p), f(b, p), f(b, q), f(a, q)], fill=col, color=None)
            n += 1
    return n


def spot(c, p, r, fill):
    """A round dot of radius r (units of the drawing) at p, filled, with no edge."""
    c.circle(p, r, color=None, fill=fill)


def key(c, x, y, entries, step=0.22, length=0.35):
    """A key: for each (colour, dash, name) a short line from (x, y) and its name on the right, one under the
    other, step apart."""
    for k, (color, dash, name) in enumerate(entries):
        yy = y - k * step
        c.path([(x, yy), (x + length, yy)], color=color, width=style.CURVE, dash=dash)
        c.label((x + length, yy), name, pos="right", gap=2)

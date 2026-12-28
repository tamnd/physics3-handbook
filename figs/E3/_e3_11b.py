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


# ---------------------------------------------------------------------------------------------- part 2 (imaging)
# bar_c(m): the field coefficient of the order m of a grating of equal bars, t = 1 for |x'| < d/4 (open half the
# period): 1/2 at m = 0 and sin(m pi/2)/(m pi) else, so 1/pi at m = 1, 0 at the even orders, -1/(3 pi) at m = 3.
# bar_image(u, ms): the irradiance |sum over the orders ms of c_m exp(-i 2 pi m u)|^2 at u = x/d, in units of the
# irradiance of the light with no grating. mtf(u): the transfer function of a round pupil with no faults,
# (2/pi)[acos u - u sqrt(1 - u^2)] for u = f_x/f_c < 1 and 0 above. lens_outline(): a biconvex outline.


def bar_c(m):
    """The field of the order m of a grating of equal bars, open for |x'| < d/4."""
    if m == 0:
        return 0.5
    return 0.0 if m % 2 == 0 else (-1) ** ((abs(m) - 1) // 2) / (abs(m) * math.pi)


def bar_image(u, ms):
    """The irradiance |sum of c_m exp(-i 2 pi m u)|^2 of the orders ms at u = x/d."""
    u = np.asarray(u, float)
    s = sum(bar_c(m) * np.exp(-2j * math.pi * m * u) for m in ms)
    return np.abs(s) ** 2


def mtf(u):
    """The transfer function of a round pupil with no faults at u = f_x/f_c."""
    u = np.clip(np.asarray(u, float), 0.0, 1.0)
    return 2 / math.pi * (np.arccos(u) - u * np.sqrt(1 - u * u))


def lens_outline(c, x, r, t=0.16, fill="accent!15"):
    """A biconvex outline of half-height r and half-thickness t at x."""
    ys = np.linspace(-r, r, 41)
    bulge = t * (1 - (ys / r) ** 2)
    pts = [(x + b, y) for b, y in zip(bulge, ys, strict=True)]
    pts += [(x - b, y) for b, y in zip(bulge[::-1], ys[::-1], strict=True)]
    c.path(pts, color="accent", width=style.CTRL, closed=True, fill=fill)


assert abs(bar_c(1) - 1 / math.pi) < 1e-15 and bar_c(2) == 0 and abs(bar_c(3) + 1 / (3 * math.pi)) < 1e-15
assert abs(float(mtf(0.0)) - 1) < 1e-15 and float(mtf(1.0)) == 0

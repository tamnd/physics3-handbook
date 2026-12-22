"""A1, Chapter 4, fig:tel-rayleigh. Two stars of equal brightness seen through a round opening, at the separations
1.5, 1 and 0.6 times the Rayleigh limit theta_R = 1.22 lambda/D (@eq:tel-rayleigh).

The light of two stars does not interfere, so the images add in intensity (@eq:itf-incoherent): each is an Airy
pattern [2 J1(x)/x]^2 from _a1_04. Top: the image, filled at 0.1, 0.3, 0.5, 0.7 and 0.9 of its brightest point,
darker for more light, out to 3 lambda/D from the middle. Bottom: the cut through both stars, the sum (solid) and
the two single patterns (dashed). The program checks the dip halfway between the stars: 0.735 of the peaks at the
Rayleigh limit, and no dip at 0.6 times it.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

import _a1_04 as k

U1 = k.X1 / math.pi
RS = np.linspace(0.0, 8.0, 8001)
IR = k.airy(math.pi * RS)
SEPS = (1.5, 1.0, 0.6)
LEVELS = (0.1, 0.3, 0.5, 0.7, 0.9)
CAPS = {1.5: r"$1.5\,\theta_\mathrm{R}$", 1.0: r"$\theta_\mathrm{R}$", 0.6: r"$0.6\,\theta_\mathrm{R}$"}


def single(u):
    return np.interp(np.abs(u), RS, IR)


def pair(x, d):
    return single(x - d / 2) + single(x + d / 2)


def peak(d):
    xs = np.linspace(-3, 3, 6001)
    return pair(xs, d).max()


mid = pair(0.0, U1) / peak(U1)
assert round(mid, 3) == 0.735
assert abs(pair(0.0, 0.6 * U1) - peak(0.6 * U1)) < 1e-9          # no dip: the middle is the brightest point

ALT = ("Three columns for two equal stars at 1.5 times, 1 times and 0.6 times the Rayleigh limit. At the top of each, "
       "the image: at 1.5 times two separate blobs; at the limit two blobs joined by a waist; at 0.6 times one "
       "oval blob. Below each, a graph of the light along the line through the stars: two dashed single patterns "
       "and their solid sum. At 1.5 times the sum has two peaks with a low valley between them, at the limit a "
       "shallow dip to about three quarters of the peaks, and at 0.6 times a single peak.")


def column(c, s):
    d = s * U1
    top = peak(d)
    box = (-3.0, 3.0, -1.4, 1.4)

    def f(x, y):
        return (single(math.hypot(x - d / 2, y)) + single(math.hypot(x + d / 2, y))) / top

    c.path([(-3, -1.4), (3, -1.4), (3, 1.4), (-3, 1.4)], color="muted", width=style.CONSTR, closed=True)
    for j, lev in enumerate(LEVELS):
        for poly in ph.contour(f, box, lev, n=110):
            if len(poly) > 3:
                c.path(poly, color=None, closed=True, fill=tint("ink", 0.85 - 0.17 * j))
    fr = ph.Frame(c, (-3, 3), (0, 1), box=(-3, -4.6, 3, -2.1))
    fr.axes(r"\theta D/\lambda" if s == 0.6 else "", "I" if s == 1.5 else "", xticks=(-2, 0, 2),
            yticks=(0, 1) if s == 1.5 else (), over=(0.25, 0.25))
    xs = np.linspace(-3, 3, 400)
    for sg in (-1, 1):
        c.path(fr.pts(xs, single(xs - sg * d / 2) / top), color="muted", width=style.VECTOR, dash="dashed")
    c.path(fr.pts(xs, pair(xs, d) / top), color="accent", width=style.CURVE)
    c.caption = CAPS[s]


@figure("a1-04-rayleigh", size=(FULL, 2.9), panels=3, alt=ALT)
def rayleigh(a, b, c):
    for cv, s in zip((a, b, c), SEPS):
        column(cv, s)

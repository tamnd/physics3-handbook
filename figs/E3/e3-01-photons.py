"""E3, Chapter 1, fig:lit-photons. A simulated picture of two-slit fringes in weak light, made of single photons.

Not a measurement. The pattern on the screen is I(x) = cos^2(pi x / p) sinc^2(x / w) with the fringe spacing p = 1
and the first zero of the envelope at w = 4.5, for x from -5 to 5 (units of the fringe spacing). Each photon lands at
a place x drawn from I by rejection, and at a height drawn evenly over the strip; numpy's default_rng with the seed
1909 fixes the picture. (a) 20 photons, (b) 200, (c) 2000. (d) 20 000 photons counted in 100 strips of width 0.1, with
I scaled to the same total; the expected counts are the integrals of I over the strips (asserted: the counts follow I within their Poisson errors, chi^2/dof < 1.5).
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

P, W, X = 1.0, 4.5, 5.0


def irr(x):
    return np.cos(np.pi * x / P) ** 2 * np.sinc(x / W) ** 2


def photons(n, rng):
    out = []
    while len(out) < n:
        x = rng.uniform(-X, X, 4 * n)
        keep = x[rng.uniform(0, 1, x.size) < irr(x)]
        out.extend(keep.tolist())
    return np.array(out[:n])


RNG = np.random.default_rng(1909)
SETS = [(photons(n, RNG), RNG.uniform(0, 1, n)) for n in (20, 200, 2000)]
MANY = photons(20000, RNG)
EDGES = np.linspace(-X, X, 101)
COUNTS = np.histogram(MANY, EDGES)[0]
MID = (EDGES[1:] + EDGES[:-1]) / 2
_xs = np.linspace(-X, X, 20001)
SCALE = 20000 * 0.1 / (irr(_xs).mean() * 2 * X)
_cum = np.concatenate([[0.0], np.cumsum(irr(_xs)[1:] + irr(_xs)[:-1])])
_exp = 20000 * np.diff(np.interp(EDGES, _xs, _cum)) / _cum[-1]   # the expected count in each strip
_ok = _exp > 5
assert ((COUNTS[_ok] - _exp[_ok]) ** 2 / _exp[_ok]).sum() / _ok.sum() < 1.5

ALT = ("Four panels. In the first three, a strip of a screen with dots, each dot one photon. (a) 20 dots, scattered "
       "with no pattern to see. (b) 200 dots, which begin to gather in vertical bands. (c) 2000 dots in clear bright "
       "bands one unit apart, with dark gaps between them, the bands weaker away from the centre. (d) A bar graph of "
       "20 000 photons counted in narrow strips, which follows a smooth curve of the fringes.")


def strip(p, xs, ys):
    p.view(-X, X, -0.1, 4.1)
    p.polygon([(-X, 0.0), (X, 0.0), (X, 4.0), (-X, 4.0)], fill="white", color="muted", width=style.CONSTR)
    for x, y in zip(xs, ys):
        p.point((x, 0.1 + 3.8 * y), None, r=0.6 if len(xs) > 500 else 1.2, color="ink")


@figure("e3-01-photons", size=(FULL - 0.1, 2.9), panels=4, cols=2, share=False, alt=ALT)
def photons_fig(a, b, c, d):
    for p, (xs, ys), lab in zip((a, b, c), SETS, ("20 photons", "200 photons", "2000 photons")):
        strip(p, xs, ys)
        p.caption = lab
    f = ph.Frame(d, (-X, X), (0.0, 1.15 * COUNTS.max()), box=(-X, 0.0, X, 4.0))
    f.axes("x", "N", "", "", xticks=[-4, -2, 0, 2, 4], yticks=[0, 500, 1000], grid=False)
    for lo, hi, n in zip(EDGES[:-1], EDGES[1:], COUNTS):
        if n:
            d.polygon([f(lo, 0), f(hi, 0), f(hi, n), f(lo, n)], fill="light", color="muted", width=0.3)
    xs = np.linspace(-X, X, 801)
    f.curve((xs, SCALE * irr(xs)), width=style.CURVE)
    d.caption = "20 000 photons, counted"

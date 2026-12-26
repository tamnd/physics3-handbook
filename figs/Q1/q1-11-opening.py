"""Q1, Chapter 11, fig:dbw-opening. A SIMULATED build-up of an electron interference pattern, in the style of the
experiment of Tonomura and co-workers (1989), with their numbers of electrons: 10, 100, 3000, 20 000 and 70 000.
The positions across the fringes are drawn at random (numpy default_rng(1989)) from the density
exp(-(x/0.9)^2) cos^2(pi x/0.4) on -1 < x < 1, the fringes of two waves under a smooth envelope, with five bright
fringes near x = 0, +-0.39 and +-0.78; the positions along the fringes are uniform. Panels a to c draw one dot for each
electron. Panels d and e would need too many dots, so they draw the counts in 100 strips as shades of grey, darker
for more electrons. The program checks the number of bright fringes and the counts.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

ALT = ("Five square panels in a row, labelled a to e, with the number of electrons under each. Panel a, 10 "
       "electrons: 10 black dots scattered with no order. Panel b, 100 electrons: dots still with no clear order. "
       "Panel c, 3000 electrons: a dense field of dots in which faint vertical bands begin to show. Panels d and e, "
       "20 000 and 70 000 electrons: the counts drawn as vertical strips of grey, which form five vertical bands, "
       "darkest in the middle, with nearly white strips between them. The word simulated stands above the middle "
       "panel.")

NS = (10, 100, 3000, 20000, 70000)
W, S = 0.9, 0.4
NBIN = 100


def density(x):
    return np.exp(-(x / W) ** 2) * np.cos(math.pi * x / S) ** 2


def sample(rng, n):
    out = []
    while len(out) < n:
        x = rng.uniform(-1, 1, 4 * n)
        keep = x[rng.uniform(0, 1, 4 * n) < density(x)]
        out.extend(keep.tolist())
    return np.array(out[:n]), rng.uniform(-1, 1, n)


RNG = np.random.default_rng(1989)
DOTS = [sample(RNG, n) for n in NS]
assert [len(x) for x, _ in DOTS] == list(NS)
GRID = np.linspace(-1, 1, 2001)
PEAKS = [GRID[i] for i in range(1, 2000) if density(GRID[i]) > density(GRID[i - 1])
         and density(GRID[i]) >= density(GRID[i + 1]) and density(GRID[i]) > 0.2]
assert [round(p, 2) for p in PEAKS] == [-0.78, -0.39, 0.0, 0.39, 0.78]


def frame(c):
    c.polygon([(-1, -1), (1, -1), (1, 1), (-1, 1)], color="ink", width=style.CTRL)


def dots(c, xs, ys, r):
    for x, y in zip(xs, ys, strict=True):
        c.point((x, y), color="ink", r=r)


def strips(c, xs):
    counts, edges = np.histogram(xs, bins=NBIN, range=(-1, 1))
    top = counts.max()
    for k in range(NBIN):
        if counts[k] == 0:
            continue
        x0, x1 = edges[k], edges[k + 1]
        c.polygon([(x0, -1), (x1, -1), (x1, 1), (x0, 1)], fill="ink", color=None,
                  opacity=round(0.9 * counts[k] / top, 3))
    return counts


@figure("q1-11-opening", size=(FULL, 1.55), panels=5, share=True, alt=ALT)
def opening(a, b, c, d, e):
    for cv, (xs, ys), n, r in ((a, DOTS[0], NS[0], 1.3), (b, DOTS[1], NS[1], 0.9), (c, DOTS[2], NS[2], 0.35)):
        dots(cv, xs, ys, r)
    for cv, (xs, _) in ((d, DOTS[3]), (e, DOTS[4])):
        counts = strips(cv, xs)
        assert counts.sum() == len(xs)
    for cv, n in zip((a, b, c, d, e), NS, strict=True):
        frame(cv)
        cv.caption = (f"{n:,}".replace(",", " ") if n >= 10000 else str(n)) + " electrons"
    c.text((0, 1.0), "simulated", pos="above", size="footnotesize", gap=3)

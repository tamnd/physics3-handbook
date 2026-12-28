"""E3, Chapter 8, fig:coh-exr-phasors. A simulated sum of N = 40 phasors of length 1 with random phases, laid head
to tail from the origin, not measured data (exr:coh-speckle-stats).

The phases are uniform in [0, 2 pi), drawn by numpy's default_rng(seed). The seeds are searched in order from 0:
- (a) a bright grain: the first seed whose sum has |S| > 1.8 sqrt(N) = 11.38, that is an irradiance above 3.24 times
  the mean N (a share e^-3.24 = 0.04 of the points);
- (b) a dark grain: the first seed whose sum has |S| < 0.25 sqrt(N) = 1.58, an irradiance below 0.0625 times the
  mean (a share 0.06 of the points).
Each walk is turned as a whole so that its sum points along +x; a common turn of all the phases changes nothing in
the statistics. The phasors are thin arrows, the sum a thick arrow from the origin to the end of the walk. Both panels
have one scale and an equal aspect ratio.
"""

import math

import numpy as np

from _e3_07 import W
from phb.figlib import figure, style

N = 40
ROOT = math.sqrt(N)


def phasors(seed):
    """The N unit phasors of the seed, as complex numbers."""
    return np.exp(2j * math.pi * np.random.default_rng(seed).random(N))


def first_seed(test):
    return next(s for s in range(100000) if test(abs(phasors(s).sum())))


SEED_BRIGHT = first_seed(lambda r: r > 1.8 * ROOT)
SEED_DARK = first_seed(lambda r: r < 0.25 * ROOT)


def walk(seed):
    """The points of the walk from the origin, turned so that the sum lies along +x, and |S|."""
    z = phasors(seed)
    s = z.sum()
    z = z * np.exp(-1j * np.angle(s))
    pts = np.concatenate([[0], np.cumsum(z)])
    return np.stack([pts.real, pts.imag], axis=1), abs(s)


WALK_B, R_B = walk(SEED_BRIGHT)
WALK_D, R_D = walk(SEED_DARK)

# ---------------------------------------------------------------------------------------------- checks
assert round(1.8 * ROOT, 2) == 11.38 and round(0.25 * ROOT, 2) == 1.58
assert R_B > 1.8 * ROOT and R_D < 0.25 * ROOT
assert abs(WALK_B[-1, 1]) < 1e-9 and abs(WALK_B[-1, 0] - R_B) < 1e-9
assert np.allclose(np.hypot(*np.diff(WALK_D, axis=0).T), 1.0)

ALT = ("Two drawings of a simulated sum of 40 arrows of equal length with random directions, laid head to tail from a "
       "starting point, with the sum drawn as a thick arrow from the start to the end. (a) A bright grain: the arrows "
       "wander but drift mostly one way, and the sum is long, about 12 arrow lengths, twice the typical length, the "
       "square root of 40. (b) A dark grain: the arrows wander round and end close to the start, and the sum is a "
       "short arrow about one arrow length long.")


def draw(c, pts, r):
    for p, q in zip(pts[:-1], pts[1:]):
        c.arrow(p, q, color="ink", width=style.CTRL)
    c.arrow(pts[0], pts[-1], color="accent", width=2.0)
    c.point(pts[0], color="ink", r=1.8)


@figure("e3-08-exr-phasors", size=(W(0.75), 2.1), panels=2, share=True, alt=ALT)
def exr_phasors(a, b):
    draw(a, WALK_B, R_B)
    a.caption = "a bright grain"
    draw(b, WALK_D, R_D)
    b.caption = "a dark grain"

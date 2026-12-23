"""A1, Chapter 8, exr:hrd-mystery-cluster. A made-up open cluster on the diagram M_G against BP-RP. The stars of the
main sequence lie on the mean dwarfs of Pecaut and Mamajek (2013), interpolated in M_G, from the turn-off at
M_G = 2.0 down to M_G = 11, with a scatter of 0.03 in colour and 0.12 in magnitude (a fixed seed, so the figure does
not change). Above the turn-off, a few stars lead to the right and up to the giants; they stand for the stars leaving
the main sequence, and their places are a sketch. The reader reads the turn-off, M_G = 2.0, and finds with the steps
of ex:hrd-cluster-age L = 10^(-0.4 (2.0 - 4.64)) = 11.4 L_sun, M = 2.0 M_sun and t = 1.8 billion years.
"""

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_08 as t

TURN = 2.0
assert abs(t.age_of_turn_off(TURN) - 1.77e9) < 0.01e9
MS = sorted((d["mg"], d["bprp"]) for d in t.dwarfs() if d["bprp"] is not None and d["mg"] is not None)
RNG = np.random.default_rng(8)
MGS = np.sort(np.concatenate([RNG.uniform(TURN, 6.0, 45), RNG.uniform(6.0, 11.0, 35)]))
STARS = [(float(np.interp(m, [p[0] for p in MS], [p[1] for p in MS])) + RNG.normal(0, 0.03),
          float(m) + RNG.normal(0, 0.12)) for m in MGS]
assert min(y for _, y in STARS) > TURN - 0.4
BRANCH = [(0.35, 1.9), (0.5, 2.0), (0.65, 2.1), (0.8, 2.2), (0.95, 2.2), (1.05, 1.7), (1.1, 1.0), (1.15, 0.6),
          (1.2, 0.6), (1.25, 0.5), (1.35, -0.2), (1.5, -0.8)]

ALT = ("An HR diagram of a cluster, absolute magnitude in the Gaia G band from 11 at the bottom to minus 1.5 at the "
       "top, against the colour BP minus RP from minus 0.2 to 3, with a grid. About 80 dots form a main sequence "
       "from magnitude 11 at colour 2.5 up to magnitude 2 at colour 0.2, where it stops. From its top a dozen dots "
       "lead to the right at magnitude 2 and then up, to a few giants near colour 1.1 to 1.5 and magnitude 1 to "
       "minus 1.")


@figure("a1-08-exr-cluster", size=(4.25, 3.3), aspect="auto", alt=ALT)
def exr_cluster(c):
    xr, yr = (-0.2, 3.0), (11.0, -1.5)
    f = ph.Frame(c, xr, yr, box=(0.0, 0.0, 3.2, 2.9))
    f.axes(r"G_\mathrm{BP} - G_\mathrm{RP}", r"M_G", "", "", xticks=[0, 1, 2, 3], yticks=[10, 8, 6, 4, 2, 0],
           grid=False, over=(0.15, 0.12))
    for x in np.arange(0.0, 3.01, 0.5):
        c.path([f(x, yr[0]), f(x, yr[1])], color="light", width=style.GRID)
    for y in range(-1, 12):
        c.path([f(xr[0], y), f(xr[1], y)], color="light", width=style.GRID)
    for x, y in STARS + BRANCH:
        c.point(f(x, y), color="series1", r=1.4)

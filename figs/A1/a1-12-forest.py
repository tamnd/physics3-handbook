"""A1, Chapter 12, fig:bbg-forest. Olbers's paradox in a forest: seen from above, a forest of random trunks around
an observer. Every line of sight ends on a trunk, so in a forest large enough the view is all bark.

The forest (figs/A1/_a1_12b.py): trunks of radius R = 0.2 m, one per square metre on average (Poisson points),
no trunk within 0.6 m of the observer (no centre within 0.8 m). A line of sight meets a trunk when a centre lies
within R of it, so the mean free path is lambda = 1 / (n 2R) = 2.5 m (in three dimensions, with stars,
1 / (n pi R^2); harrison1987 uses the same picture). The mean length of a line of sight is then
0.8 + lambda - pi R / 4 = 3.14 m: the cleared disc of the centres, the free path, less the mean depth of the point
of contact in front of the centre. The program checks it over 50 forests and 72 lines each (3.15 m; the lines of
one forest share their trunks, so one forest by itself is a poor sample), and checks that the 48 lines drawn all end
inside the window. The seed of the drawing is 9.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style

from _a1_12b import FOREST_CLEAR, FOREST_LAMBDA, FOREST_R, forest, sight

SEED = 9
W, H = 12.0, 6.0                              # m: the window is 2W by 2H
N_RAYS = 48
TRUNKS = forest(SEED)
ANGLES = 2 * math.pi * (np.arange(N_RAYS) + 0.5) / N_RAYS
ENDS = [sight(TRUNKS, a) for a in ANGLES]
MEAN_THEORY = FOREST_CLEAR + FOREST_R + FOREST_LAMBDA - math.pi * FOREST_R / 4
SAMPLE = [sight(forest(s), a) for s in range(101, 151) for a in 2 * math.pi * (np.arange(72) + 0.5) / 72]

assert FOREST_LAMBDA == 2.5 and abs(MEAN_THEORY - 3.143) < 0.001
assert all(abs(L * math.cos(a)) < W - 0.25 and abs(L * math.sin(a)) < H - 0.25 for L, a in zip(ENDS, ANGLES))
assert all(math.isfinite(L) for L in SAMPLE) and abs(np.mean(SAMPLE) - MEAN_THEORY) < 0.1

ALT = ("A view from above of a forest: about three hundred small dark discs, the trunks, scattered at random over "
       "a rectangle 24 metres wide and 12 metres high. At the centre a dot marks the observer, and 48 straight lines "
       "of sight go out from it in all directions. Each line stops at the first trunk it meets, most within a few "
       "metres, a few after 5 to 10 metres. A scale bar shows 5 metres.")


@figure("a1-12-forest", size=(WIDE, 2.4), alt=ALT)
def forest_view(c):
    c.path([(-W, -H), (W, -H), (W, H), (-W, H)], color="ink", width=style.AXIS, closed=True)
    for x, y in TRUNKS:
        if abs(x) < W - FOREST_R and abs(y) < H - FOREST_R:
            c.circle((x, y), FOREST_R, color=None, fill="ink")
    for L, a in zip(ENDS, ANGLES):
        c.path([(0, 0), (L * math.cos(a), L * math.sin(a))], color="accent", width=style.CTRL)
    c.point((0, 0), color="accent", r=2.0)
    c.path([(-W, -H - 0.9), (-W + 5, -H - 0.9)], color="ink", width=style.VECTOR)
    for x in (-W, -W + 5):
        c.tick((x, -H - 0.9), (0, 1), length=4)
    c.text((-W + 5, -H - 0.9), "5 m", pos="right", gap=3)
    c.text((W, -H - 0.9), "the dot at the centre is you", pos="left", gap=0)

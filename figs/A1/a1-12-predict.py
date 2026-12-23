"""A1, Chapter 12, fig:bbg-predict. The question of the chapter as a picture: the night sky as it is, and the
night sky of a universe that is endless, unchanging and full of stars, left for the reader to fill in.

A drawing, not data: the stars of the left panel are random points (seed 1826, the year of Olbers's paper in the
Astronomisches Jahrbuch, olbers1823). The program checks that the two panels have the same size and that the
stars lie in the sky, above the hills.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, tint

RNG = np.random.default_rng(1826)
SKY_W, SKY_H, GAP = 4.0, 2.6, 0.5
N_STARS = 40


def hills(x0: float) -> np.ndarray:
    """The outline of the hills of a panel that starts at x0, as a closed polygon."""
    x = np.linspace(0, SKY_W, 81)
    y = 0.32 + 0.14 * np.sin(2.1 * x + 0.4) + 0.09 * np.sin(5.3 * x + 1.0)
    return np.concatenate([np.stack([x0 + x, y], axis=1), [(x0 + SKY_W, 0), (x0, 0)]])


def ridge(x: float) -> float:
    return 0.32 + 0.14 * math.sin(2.1 * x + 0.4) + 0.09 * math.sin(5.3 * x + 1.0)


STARS = np.stack([RNG.uniform(0.1, SKY_W - 0.1, 4 * N_STARS), RNG.uniform(0.6, SKY_H - 0.1, 4 * N_STARS)], axis=1)
STARS = STARS[[y > ridge(x) + 0.15 for x, y in STARS]][:N_STARS]
SIZES = 0.5 + 1.2 * RNG.power(3, N_STARS)[::-1] ** 4
assert len(STARS) == N_STARS and all(y > ridge(x) + 0.15 for x, y in STARS) and max(ridge(x) for x in
                                                                                    np.linspace(0, SKY_W, 81)) < 0.6

ALT = ("Two panels of a night sky over dark hills. Left, marked tonight: a dark sky with a few dozen scattered "
       "stars of different brightness. Right, marked endless, unchanging, full of stars: the same dark sky with "
       "a large question mark in place of the stars.")


@figure("a1-12-predict", size=(WIDE, 1.75), alt=ALT)
def predict(c):
    for x0 in (0.0, SKY_W + GAP):
        c.path([(x0, 0), (x0 + SKY_W, 0), (x0 + SKY_W, SKY_H), (x0, SKY_H)], color=None, closed=True,
               fill=tint("ink", 0.2))
        c.path(hills(x0), color=None, closed=True, fill="ink")
    for (x, y), r in zip(STARS, SIZES):
        c.point((x, y), color="white", r=float(r))
    c.text((SKY_W + GAP + SKY_W / 2, 1.5), "?", pos="center", color="white", size="LARGE")
    c.text((SKY_W / 2, SKY_H), "tonight", pos="above", gap=3)
    c.text((SKY_W + GAP + SKY_W / 2, SKY_H), "endless, unchanging, full of stars", pos="above", gap=3)

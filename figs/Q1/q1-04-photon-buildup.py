"""Q1, Chapter 4, fig:pho-photon-buildup. A simulation, not a measurement: the image of two slits built from single
photons. Each photon lands at a place drawn at random with a probability proportional to the intensity of the wave,
cos^2(pi x / 0.27) under the envelope sinc^2(x / 1.3), uniform in height. Four panels of 20, 200, 2000 and 20000
photons (the last as the shading of a grid of counts), and the histogram of the 20000 with the intensity."""

import math
import random

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph
from phb.figlib.tikz import tint

ALT = ("Five panels side by side. The first four are squares with black dots at random places: 20 dots with no "
       "pattern, 200 dots, 2000 dots in which vertical bands with more dots and bands with fewer dots alternate, "
       "and 20000 dots shown as grey shading with seven dark vertical bands, darkest in the middle. The fifth "
       "panel is a plot of the number of dots against the horizontal position, a histogram of the 20000 dots, "
       "with a smooth curve of the wave intensity, the square of a cosine under a wider envelope, drawn through "
       "it.")

PERIOD, WIDTH = 0.27, 1.3


def intensity(x: float) -> float:
    """The intensity of the wave at x (from -1 to 1), 1 at the centre."""
    u = math.pi * x / WIDTH
    env = 1.0 if u == 0 else (math.sin(u) / u) ** 2
    return env * math.cos(math.pi * x / PERIOD) ** 2


def photons(n: int, seed: int = 7) -> list[tuple[float, float]]:
    """n places (x, y) in the square from -1 to 1, drawn by rejection from the intensity."""
    rng = random.Random(seed)
    out = []
    while len(out) < n:
        x = rng.uniform(-1, 1)
        if rng.random() < intensity(x):
            out.append((x, rng.uniform(-1, 1)))
    return out


ALL = photons(20000)
BINS = 40
COUNTS = [0] * BINS
for _x, _ in ALL:
    COUNTS[min(BINS - 1, int((_x + 1) / 2 * BINS))] += 1
MEAN = sum(intensity(-1 + (k + 0.5) * 2 / 400) for k in range(400)) / 400
assert abs(sum(COUNTS) - 20000) == 0 and max(COUNTS) > 3 * COUNTS[0]


def frame(c):
    c.polygon([(-1, -1), (1, -1), (1, 1), (-1, 1)], color="ink", width=style.AXIS)


@figure("q1-04-photon-buildup", size=(FULL, 1.45), panels=5, share=False, alt=ALT)
def photon_buildup(a, b, d, e, f):
    for c, n in ((a, 20), (b, 200), (d, 2000)):
        frame(c)
        for x, y in ALL[:n]:
            c.point((x, y), color="ink", r=0.9 if n < 2000 else 0.45)
        c.caption = f"{n} photons"
    grid = [[0] * 30 for _ in range(30)]
    for x, y in ALL:
        grid[min(29, int((x + 1) * 15))][min(29, int((y + 1) * 15))] += 1
    top = max(max(col) for col in grid)
    for i, col in enumerate(grid):
        for j, n in enumerate(col):
            if n:
                x0, y0 = -1 + i / 15, -1 + j / 15
                e.path([(x0, y0), (x0 + 1 / 15, y0), (x0 + 1 / 15, y0 + 1 / 15), (x0, y0 + 1 / 15)], color=None,
                       closed=True, fill=tint("ink", 1 - n / top))
    frame(e)
    e.caption = "20000 photons"
    g = ph.Frame(f, (-1, 1), (0, 1.15 * max(COUNTS)), box=(-1, -1, 1, 1))
    g.axes("x", "N", xticks=[], yticks=[], grid=False, over=0.1)
    for k, n in enumerate(COUNTS):
        x0 = -1 + 2 * k / BINS
        f.region([g(x0, 0), g(x0 + 2 / BINS, 0), g(x0 + 2 / BINS, n), g(x0, n)], color="accent",
                 k=style.REGION_STRONG)
    g.curve(lambda x: intensity(x) * 20000 / BINS / MEAN, -1, 1, color="accent", n=300)
    f.caption = "histogram"

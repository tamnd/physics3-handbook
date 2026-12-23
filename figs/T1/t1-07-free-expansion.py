"""T1, Chapter 7, fig:sdl-free-expansion. The free expansion of a gas into an empty half of a box.

(a) N = 40 molecules in the left half, a wall in the middle, nothing in the right half. (b) The wall pulled out:
the same 40 molecules spread over the whole box, at the same temperature (for an ideal gas the internal energy does
not change, and no work or heat crosses the walls). The places are drawn at random with a fixed seed, one in each
cell of a grid so that no two dots overlap. The chance that all 40 are back in the left half at one moment is
(1/2)^40 = 9.1e-13. Asserted: that chance, and that (b) has 20 molecules in each half.
"""

import random

from phb.figlib import WIDE, figure, style, tint

N = 40
CHANCE = 0.5 ** N
assert f"{CHANCE:.1e}" == "9.1e-13"



def scatter(nx, ny, x0, x1, y0, y1, rng):
    """nx by ny points, one at random in each cell of a grid over the rectangle, so that none sit on top of others."""
    dx, dy = (x1 - x0) / nx, (y1 - y0) / ny
    return [(x0 + (i + rng.uniform(0.2, 0.8)) * dx, y0 + (j + rng.uniform(0.2, 0.8)) * dy)
            for i in range(nx) for j in range(ny)]


rng = random.Random(7)
LEFT = rng.sample(scatter(6, 7, 0.06, 0.94, 0.06, 0.94, rng), N)
BOTH = scatter(10, 4, 0.06, 1.94, 0.06, 0.94, rng)
n_left = sum(1 for x, _ in BOTH if x < 1)
assert len(BOTH) == N and n_left == 20

ALT = ("Two drawings of a box, each twice as wide as it is high. (a) A wall in the middle; 40 dots, the molecules, "
       "fill the left half, and the right half is empty. (b) The wall is gone, drawn as a dashed line, and the 40 "
       "dots are spread over the whole box.")


def box(c):
    c.polygon([(0, 0), (2, 0), (2, 1), (0, 1)], fill=tint("muted", 0.92), color="ink", width=style.CURVE)


@figure("t1-07-free-expansion", size=(WIDE, 1.45), panels=2, alt=ALT)
def free_expansion(a, b):
    box(a)
    a.path([(1, 0), (1, 1)], color="ink", width=2.0)
    for p in LEFT:
        a.point(p, r=1.3)
    a.text((1.5, 0.5), "empty", pos="center", color="mutedtext")
    a.caption = "before"
    box(b)
    b.path([(1, 0), (1, 1)], color="muted", width=style.CTRL, dash="dashed")
    for p in BOTH:
        b.point(p, r=1.3)
    b.caption = "after"

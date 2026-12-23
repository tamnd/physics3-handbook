"""A1, Chapter 10, fig:mwy-predict. The question of the chapter as a picture: a disk of stars seen edge-on, with
three places where the Sun might be (a diagram not to scale, its thickness drawn larger).

The stars are random points, more of them near the middle (an exponential fall of scale 4 units along the disk and
0.35 units across it), with a bulge at the centre. A is at the centre, B halfway to the edge, C near the edge.
"""

import numpy as np

from phb.figlib import WIDE, figure, style, tint

from _a1_10 import not_to_scale

RNG = np.random.default_rng(1785)
R_EDGE = 15.0

ALT = ("A diagram not to scale: a thin flat disk of stars seen from the side, crowded and bulging at the middle and "
       "thinning toward both ends. Three small circles on the mid-plane of the disk are marked A at the centre, B "
       "halfway from the centre to the right-hand edge, and C near that edge.")


def stars(n: int) -> np.ndarray:
    """n random points of the disk and the bulge."""
    x = RNG.laplace(0, 4.0, 3 * n)
    x = x[np.abs(x) < R_EDGE][:n]
    y = RNG.laplace(0, 0.35, len(x)) * (1 - 0.6 * np.abs(x) / R_EDGE)
    bx, by = RNG.normal(0, 1.4, n // 5), RNG.normal(0, 0.9, n // 5)
    return np.concatenate([np.stack([x, y], axis=1), np.stack([bx, by], axis=1)])


@figure("a1-10-predict", size=(WIDE, 1.45), alt=ALT)
def predict(c):
    t = np.linspace(0, 2 * np.pi, 145)
    c.polygon(np.stack([R_EDGE * np.cos(t), 1.1 * np.sin(t)], axis=1), fill=tint("ink", 0.93), color=None)
    c.polygon(np.stack([2.4 * np.cos(t), 1.6 * np.sin(t)], axis=1), fill=tint("ink", 0.85), color=None)
    for p in stars(700):
        c.point(p, color="muted", r=0.45)
    for name, x in (("A", 0.0), ("B", 7.5), ("C", 13.0)):
        c.circle((x, 0), 0.42, color="accent", width=style.VECTOR)
        c.path([(x, 0.5), (x, 1.7)], color="accent", width=style.CONSTR)
        c.text((x, 1.75), name, pos="above", gap=0)
    not_to_scale(c, (R_EDGE, -1.9), pos="left")

"""E1, Chapter 1, fig:chg-two-spheres. Induction with two spheres that touch, with no ground.

A positive rod near the left sphere. (a) The spheres touch: three electrons gather on the near side of the left sphere,
and three plus signs are left on the far side of the right sphere. (b) The spheres are pulled apart with the rod in
place. (c) The rod is taken away: each sphere keeps its charge, spread over it, three minus signs on the left and three
plus signs on the right, equal and opposite.
"""

import math

from _e1_01 import rod, sign, sphere

from phb.figlib import FULL, figure

R = 0.6
N = 3


def arc_pts(c0, n, r, a0, a1):
    return [(c0[0] + r * math.cos(math.radians(a0 + (a1 - a0) * (k + 0.5) / n)),
             c0[1] + r * math.sin(math.radians(a0 + (a1 - a0) * (k + 0.5) / n))) for k in range(n)]


def stage(c, gap, rod_on=True, spread=False):
    left, right = (0, 0), (2 * R + gap, 0)
    sphere(c, left, R, stand=0.8)
    sphere(c, right, R, stand=0.8)
    if rod_on:
        rod(c, -1.85, -0.17, -0.75, 0.17, 1, n=3)
    c.path([(-1.9, R + 0.05), (4 * R + 0.9 + 0.05, -R - 0.85)], color=None)   # the same frame in each panel
    if spread:
        minus = arc_pts(left, N, 0.72 * R, 30, 390)
        plus = arc_pts(right, N, 0.72 * R, 30, 390)
    else:
        minus = arc_pts(left, N, 0.72 * R, 105, 255)
        plus = arc_pts(right, N, 0.72 * R, -75, 75)
    for p in minus:
        sign(c, p, -1)
    for p in plus:
        sign(c, p, 1)
    assert len(minus) == len(plus)


ALT = ("Three panels. Two metal spheres on insulating stands touch each other, with a positive rod near the left "
       "sphere; electrons gather on the left sphere and the right sphere becomes positive. The spheres are pulled "
       "apart while the rod stays. The rod is removed: the left sphere is negative and the right sphere positive, "
       "with equal charges.")


@figure("e1-01-two-spheres", size=(FULL, 1.45), panels=3, alt=ALT)
def two_spheres(a, b, c):
    stage(a, 0.0)
    a.caption = "spheres touch"
    stage(b, 0.9)
    b.caption = "pulled apart"
    stage(c, 0.9, rod_on=False, spread=True)
    c.caption = "rod taken away"

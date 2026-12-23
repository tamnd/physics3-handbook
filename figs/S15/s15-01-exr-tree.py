"""S15, Chapter 1, fig:fan-exr-tree (exr:fan-tree). (a) Mai, eyes 1.50 m above level ground, 15.0 m from a tree, sights
its top at 40 degrees: a dotted level line from her eyes, the line of sight and the arc. The tree is 14.09 m high
(TR_* of _s15_01c.py), drawn to scale. (b) A tower behind a fence, sighted at 25 degrees from a first point and at 40
degrees from a second point 30.0 m closer (TW_* of _s15_01c.py: 67.5 m from the first point, 33.0 m high), to
scale; the distance x from the second point to the foot is marked. The reader marks the right triangles.
"""

import numpy as np

from _s15_01c import TR_D, TR_EYE, TR_H, TR_T, TW_D, TW_T1, TW_T2, TW_UP, TW_W, tand

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (TR_D, TR_EYE, TR_T, TW_T1, TW_T2, TW_W) == (15.0, 1.50, 40.0, 25.0, 40.0, 30.0)
assert f"{TR_H:.2f}" == "14.09" and f"{TW_D:.1f}" == "67.5" and f"{TW_UP + TR_EYE:.1f}" == "33.0"

ALT = ("Two panels. (a) A person stands on level ground at the left. A dotted level line runs from her eyes to a tree "
       "on the right, and a line of sight rises from her eyes to the top of the tree at an angle marked 40 degrees. "
       "Her eyes are marked 1.50 m above the ground, and the distance along the ground to the tree is marked 15.0 m. "
       "(b) A tall tower stands on the right behind a low fence. A person stands at two points on the ground to the "
       "left, marked 30.0 m apart. From the first point a line of sight rises to the top of the tower at 25 degrees, "
       "and from the second point at 40 degrees. The distance from the second point to the foot of the tower is "
       "marked x.")

PH = TR_EYE / 0.91             # the height of the stick person, so that the eyes are at TR_EYE


def sight(c, x, top, t, r):
    """A person at x on the ground, the dotted level line from the eyes, the line of sight to `top` and its arc."""
    ph.person(c, (x, 0.0), h=PH, arm=-70.0)
    eye = np.array([x, TR_EYE])
    c.path([tuple(eye), (top[0], TR_EYE)], color="muted", width=style.CONSTR, dash="dotted")
    c.path([tuple(eye), tuple(top)], color="series1", width=style.CTRL)
    c.angle(tuple(eye), (top[0], TR_EYE), tuple(top), rf"{t:.0f}^\circ", r=r)


@figure("s15-01-exr-tree", size=(5.1, 2.0), panels=2, ratios=(0.75, 1.25), share=False, alt=ALT)
def tree(a, b):
    a.caption = "the tree"
    a.path([(TR_D, 0.0), (TR_D, TR_H - 4.6)], color="ink", width=1.6)
    a.circle((TR_D, TR_H - 2.6), 2.6, color="ink", width=style.VECTOR, fill="series3!25")
    sight(a, 0.0, (TR_D, TR_H), TR_T, 22)
    ph.ground(a, -1.5, TR_D + 3.5, 0.0)
    ph.dimension(a, (0.0, 0.0), (TR_D, 0.0), r"15.0\,\mathrm{m}", offset=-1.6)
    ph.dimension(a, (-1.0, 0.0), (-1.0, TR_EYE), None)
    a.label((-1.0, TR_EYE / 2), r"1.50\,\mathrm{m}", pos="left", gap=2)

    b.caption = "the tower"
    top = np.array([TW_D, TW_UP + TR_EYE])
    b.path([(TW_D, 0.0), (TW_D + 7.0, 0.0), (TW_D + 7.0, top[1]), (TW_D, top[1])], color="ink",
           width=style.VECTOR, closed=True, fill="muted!25")
    fx = TW_D - 6.0
    b.path([(fx - 4.0, 2.2), (fx + 4.0, 2.2)], color="ink", width=style.CTRL)
    for k in range(5):
        b.path([(fx - 4.0 + 2.0 * k, 0.0), (fx - 4.0 + 2.0 * k, 2.8)], color="ink", width=style.CTRL)
    sight(b, 0.0, top, TW_T1, 30)
    sight(b, TW_W, top, TW_T2, 22)
    ph.ground(b, -3.0, TW_D + 10.0, 0.0)
    ph.dimension(b, (0.0, 0.0), (TW_W, 0.0), r"30.0\,\mathrm{m}", offset=-4.0)
    ph.dimension(b, (TW_W, 0.0), (TW_D, 0.0), "x", offset=-4.0)
    assert abs(top[1] - TR_EYE - (TW_D - TW_W) * tand(TW_T2)) < 1e-9

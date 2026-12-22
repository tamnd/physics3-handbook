"""S14, Chapter 8, fig:trd-opening (index.md). (a) A person walks to the right; a dashed circle marks the back foot,
which pushes on the ground. (b) The foot and the ground of the circle, magnified and pulled apart so that each force
sits on its own body: the push of the ground on the foot (up and forward) and the push of the foot on the ground
(down and back). The two arrows have the same length and carry the same mark: they are one interaction pair. No
values; the direction (up and forward) is the one of the push-off at the end of a step (sec:trd-walking).
"""

import numpy as np

from _s14_08a import pair_marks, walker

from phb.figlib import figure, style
from phb.figlib import physics as ph

V = np.array([0.24, 0.46])          # the push of the ground on the foot; the push of the foot on the ground is -V

ALT = ("Two panels. (a) A stick person walks to the right on hatched ground. A dashed circle surrounds the back foot. "
       "(b) The back foot and the ground under it, drawn larger and pulled apart. From the sole of the foot an arrow "
       "points up and forward, marked push of the ground on the foot. From the top of the ground an arrow of the "
       "same length points down and back, marked push of the foot on the ground. Each arrow has one small stroke "
       "across it.")


def shoe(c, x0, y0, w=0.62, h=0.16):
    """A shoe seen from the side, facing right, its sole on the line y0 from x0 to x0 + w, with the lower leg on it."""
    pts = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + 0.5 * h), (x0 + 0.8 * w, y0 + h), (x0 + 0.3 * w, y0 + 1.3 * h),
           (x0 + 0.08 * w, y0 + 1.6 * h), (x0, y0 + 1.2 * h)]
    c.path(pts, color="ink", width=style.VECTOR, closed=True, fill="muted!25")
    c.path([(x0 + 0.06 * w, y0 + 1.45 * h), (x0 - 0.2 * w, y0 + 3.6 * h)], color="ink", width=style.CURVE)
    c.path([(x0 + 0.3 * w, y0 + 1.3 * h), (x0 + 0.06 * w, y0 + 3.4 * h)], color="ink", width=style.CURVE)


@figure("s14-08-opening", size=(5.3, 2.1), panels=2, ratios=(1.0, 1.25), alt=ALT)
def opening(a, b):
    ph.ground(a, 0.0, 1.6, 0.0)
    foot = walker(a, (0.75, 0.0), h=1.3)
    a.circle(tuple(foot + (0.03, 0.06)), 0.17, color="ink", width=style.CTRL, dash="dashed")

    gy, fy = 0.0, 0.42            # the top of the ground and the sole of the foot, pulled apart
    b.path([(0.0, gy), (1.5, gy), (1.5, gy - 0.28), (0.0, gy - 0.28)], color="ink", width=style.VECTOR, closed=True,
           fill="muted!15")
    for x in np.arange(0.08, 1.5, 0.16):
        b.path([(x, gy - 0.05), (x - 0.1, gy - 0.2)], color="muted", width=style.CONSTR)
    shoe(b, 0.45, fy)
    p_foot, p_ground = np.array([0.72, fy]), np.array([0.72, gy])
    ph.force(b, p_foot, V)
    ph.force(b, p_ground, -V)
    pair_marks(b, p_foot, V)
    pair_marks(b, p_ground, -V)
    b.text(tuple(p_foot + V), "push of the ground on the foot", pos="right", gap=4)
    b.text(tuple(p_ground - V), "push of the foot on the ground", pos="right", gap=4)

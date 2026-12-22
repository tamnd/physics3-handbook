"""S14, Chapter 10, fig:frc-exr-slide (exr:frc-slide, made up). A straight playground slide seen from the side,
L = 3.4 m, h = 1.6 m and d = 3.0 m (SL_* of _s14_10c), drawn to scale in metres, rising to the right. An upright post
holds its top, a short level step sits at the top and a ladder leads down from it to the right. A child sits at the
top, ready to slide down to the left. A label gives L beside the middle of the slide, a dimension line
right of the ladder gives h, the height of the step, and another gives d under the ground.
"""

import math

from _s14_10a import board
from _s14_10c import SL_D, SL_H, SL_L

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (SL_L, SL_H, SL_D) == (3.4, 1.6, 3.0)
assert abs(math.hypot(SL_H, SL_D) - SL_L) < 0.01

ALT = ("A side view of a straight playground slide that falls from the upper right to the lower left. An upright post "
       "holds its top, and a ladder leads down from the top to the ground on the right. A child sits at the top, "
       "ready to slide down to the left. The slide is marked L = 3.4 m. A double arrow to the right of the ladder, "
       "from the ground to the level of the top, is marked h = 1.6 m. A double arrow under the ground from the foot "
       "of the slide to the foot of the post is marked d = 3.0 m.")


def child(c, s, at):
    """A child sitting on the slope s at `at` along it, facing down the slope (to the left)."""
    u, n = s.u, s.n
    hip = s.at(at, 0.12)
    knee = hip - 0.34 * u + 0.1 * n
    foot = knee - 0.3 * u - 0.05 * n
    neck = hip + (0.0, 0.42)
    c.path([tuple(foot), tuple(knee), tuple(hip), tuple(neck)], color="ink", width=style.CURVE)
    c.path([tuple(neck - (0.0, 0.05)), tuple(neck + (-0.28, -0.12))], color="ink", width=style.CURVE)
    c.circle(tuple(neck + (0.0, 0.13)), 0.12, color="ink", width=style.VECTOR, fill="white")


@figure("s14-10-exr-slide", size=(3.9, 1.95), alt=ALT)
def slide(c):
    s = board(c, 0.0, SL_L, SL_H, thick=0.05, prop=False, ground=(0.3, 1.1))
    top = s.at(SL_L, 0.0)
    # the post under the top, the step and the ladder
    c.path([(SL_D, 0.0), (SL_D, SL_H)], color="ink", width=style.VECTOR)
    c.path([(SL_D, top[1]), (SL_D + 0.3, top[1])], color="ink", width=style.VECTOR)
    lo, hi = (SL_D + 0.75, 0.0), (SL_D + 0.3, top[1])
    for dx in (0.0, 0.12):
        c.path([(lo[0] + dx, lo[1]), (hi[0] + dx, hi[1])], color="ink", width=style.CTRL)
    for k in range(1, 6):
        t = k / 6
        x, yy = lo[0] + t * (hi[0] - lo[0]), lo[1] + t * (hi[1] - lo[1])
        c.path([(x, yy), (x + 0.12, yy)], color="ink", width=style.CTRL)
    child(c, s, SL_L - 0.25)
    # the three sides
    c.text(tuple(s.at(SL_L / 2, 0.0)), "$L = 3.4$ m", pos="above left", gap=3)
    xh = SL_D + 1.0
    c.helper((SL_D + 0.5, SL_H), (xh + 0.08, SL_H))
    ph.dimension(c, (xh, 0.0), (xh, SL_H), None, ext=False)
    c.text((xh, SL_H / 2), "$h = 1.6$ m", pos="right", gap=4)
    ph.dimension(c, (0.0, 0.0), (SL_D, 0.0), None, offset=-0.3)
    c.text((SL_D / 2, -0.3), "$d = 3.0$ m", pos="below", gap=3)

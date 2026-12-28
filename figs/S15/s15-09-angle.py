"""S15, Chapter 9, fig:trq-angle (ex:trq-spanner-angle). The spanner of fig:trq-spanner (handle 0.25 m to the left of
the axis), pushed at its end P with 40 N at 60 degrees to the line from the axis, down and out along the handle, so
the nut turns counterclockwise seen from the front. (a) The dashed line of the push and the line from the axis O that
meets it at a right angle at Q: the lever arm r_perp = r sin(theta) = 0.217 m (_s15_09a.SA_RPERP). The angle of the
triangle OQP at P is theta too (the two lines cross at P). (b) The push split at P into a part along the handle,
F cos(theta), and a part across it, F sin(theta) = 34.6 N (_s15_09a.SA_FPERP), down. Arrows are not to scale.
"""

import numpy as np

from _s15_09a import SA_RPERP, SA_TH, SP_R, axis_mark, spanner, unit

from phb.figlib import figure, style
from phb.figlib import physics as ph

L = 0.15                       # the length of the push arrow in the drawing
D = unit(180.0 + SA_TH)        # the direction of the push

ALT = ("Two panels, each with the spanner seen from the front, the handle to the left of the nut, whose centre is "
       "the axis, marked by a small circle with a dot. An arrow marked F starts at the end of the handle and points "
       "down and to the left, at an angle theta to the dashed line that continues the handle. (a) A dashed line "
       "runs along the arrow and back above the handle. A solid line from the axis meets it at a right angle and "
       "is marked r perpendicular. The handle from the axis to its end is marked r. (b) The arrow is split into "
       "a dashed part along the handle, marked F cos theta, and a part straight down, marked F sin theta.")


def base(c):
    """The spanner, the axis, the push at the end P and the angle theta. Gives back P."""
    p = spanner(c, (0.0, 0.0), SP_R)
    axis_mark(c, (0.0, 0.0), 0.011)
    c.helper(tuple(p), (p[0] - 0.09, 0.0))
    c.arrow(tuple(p), tuple(p + L * D), color="accent", width=style.CURVE, label="F", pos="below left")
    c.angle(tuple(p), (p[0] - 0.1, 0.0), tuple(p + 0.1 * D), label=r"\theta", r=13)
    return p


@figure("s15-09-angle", size=(4.6, 1.9), panels=2, alt=ALT)
def angle_fig(a, b):
    a.caption = "the lever arm"
    b.caption = "the part across"
    p = base(a)
    q = p + np.dot(-p, D) * D                              # the foot of the line from the axis, at right angles
    assert f"{np.hypot(*q):.4f}" == f"{SA_RPERP:.4f}"
    a.path([tuple(p + 1.1 * L * D), tuple(q - 0.05 * D)], color="muted", width=style.CTRL, dash="dashed")
    a.path([(0.0, 0.0), tuple(q)], color="ink", width=style.VECTOR)
    a.right_angle(tuple(q), (0.0, 0.0), tuple(p))
    a.label(tuple(q / 2), r"r_\perp", pos="above right", gap=3)
    ph.dimension(a, (0.0, -0.045), (p[0], -0.045), "r", offset=0.0, ext=False)
    p = base(b)
    along = p + L * np.cos(np.radians(SA_TH)) * np.array([-1.0, 0.0])
    across = p + L * np.sin(np.radians(SA_TH)) * np.array([0.0, -1.0])
    b.arrow(tuple(p), tuple(along), color="ink", width=style.VECTOR, dash="dashed")
    b.label(tuple(along), r"F\cos\theta", pos="above left", gap=2)
    b.arrow(tuple(p), tuple(across), color="ink", width=style.VECTOR, label=r"F\sin\theta", pos="right")
    b.helper(tuple(along), tuple(p + L * D))
    b.helper(tuple(across), tuple(p + L * D))

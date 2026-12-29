"""S15, Chapter 12, fig:amo-arms-work (sec:amo-spin-energy). One hand of the skater seen from above while the arms
come in, not to scale: the axis at the origin with the head round it, the circle of the hand with the arms out
(dashed), and the spiral path of the hand as it turns counterclockwise and moves inward (arm_path of _s15_12b.py:
L stays the same, omega = L/I(r), and the hand moves in at a steady speed, drawn much faster than a real pull). At
one point of the path, the pull of the arm on the hand, toward the axis, and the velocity v of the hand, along the
path, with the angle theta between them, less than 90 degrees (ARM_ANGLE). No numbers.
"""

import math

from _s15_12b import ARM_ANGLE, ARM_R0, ARM_S, TOP_HEAD, arm_path, arm_point

from phb.figlib import figure, style
from phb.figlib import physics as ph

P, V = arm_point(ARM_S)
PULL = (-P[0] / math.hypot(*P), -P[1] / math.hypot(*P))
A_PULL = math.degrees(math.atan2(PULL[1], PULL[0]))
A_V = math.degrees(math.atan2(V[1], V[0]))
assert 55 < ARM_ANGLE < 80
# the angle from the pull to the velocity, counterclockwise, is the angle theta (less than 90 degrees)
assert abs(((A_PULL - A_V) % 360) - ARM_ANGLE) < 1e-6    # the pull is ARM_ANGLE counterclockwise from v

ALT = ("A view from above. A small circle in the middle is the head of the skater, with a dot for the axis. A dashed "
       "circle round it shows where the hand goes round with the arms out. A coloured spiral starts on the dashed "
       "circle at the lower right, turns counterclockwise and comes closer to the axis, and ends with an arrow at "
       "the upper left: the path of the hand. At a point on the spiral, one arrow marked pull points at the axis, "
       "and another arrow marked v points along the spiral. A small arc between them marks the angle theta, less "
       "than a right angle.")


@figure("s15-12-arms-work", size=(2.6, 2.3), alt=ALT)
def arms_work(c):
    c.view(-0.98, 0.98, -0.92, 0.95)
    c.circle((0.0, 0.0), ARM_R0, color="muted", width=style.CONSTR, dash="dashed")
    c.circle((0.0, 0.0), TOP_HEAD, color="ink", width=style.VECTOR, fill="white")
    c.point((0.0, 0.0), r=1.1)
    pts = [(x, y) for x, y, _ in arm_path()]
    c.path(pts, color="accent", width=style.CURVE, arrow="->", smooth=True)
    c.circle(pts[0], 0.03, color="ink", width=style.CTRL, fill="white")
    c.point(P, r=1.6)
    ph.force(c, P, (0.34 * PULL[0], 0.34 * PULL[1]))
    ph.force(c, P, (0.42 * V[0], 0.42 * V[1]), label="v")
    mid = (P[0] + 0.22 * PULL[0], P[1] + 0.22 * PULL[1])         # under the middle of the arrow, clear of the head
    c.text(mid, "pull", pos="below", gap=3)
    c.arc(P, 0.13, A_V, A_V + ARM_ANGLE, color="ink", width=style.CONSTR)
    am = math.radians(A_V + ARM_ANGLE / 2)
    c.label((P[0] + 0.24 * math.cos(am), P[1] + 0.24 * math.sin(am)), r"\theta", pos="center", gap=0)

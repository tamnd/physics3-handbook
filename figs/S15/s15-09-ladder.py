"""S15, Chapter 9, fig:trq-ladder (der:trq-ladder), the still of the moving figure trq-ladder. A uniform ladder at
70 degrees to the floor (_s15_09d.LAD_THETA), drawn by itself, 3.0 units long (LAD_LEN), with the wall on its right.
Its four forces act at their points: the weight F_g down at the middle, the normal force F_N up at the foot, the
static friction F_{f,s} at the foot toward the wall and the push F_W of the wall at the top, away from the wall. The
axis mark sits at the foot. Dashed lines give the two lever arms about the foot: the level distance (L/2) cos theta
from the foot to the line of the weight, and the height L sin theta of the line of the wall push. The arrows are not
to scale: at 70 degrees F_W and F_{f,s} are 0.18 of F_g, and they are drawn 0.42 as long as F_g and F_N. The
friction starts at the foot and points to the right, with its label under it; the dashed level line goes on from
its head.
"""

import math

from _s15_09a import axis_mark, ladder
from _s15_09d import LAD_LEN, LAD_THETA

from phb.figlib import figure, style
from phb.figlib import physics as ph

UPDOWN, ACROSS = 1.0, 0.42     # the lengths of the arrows in the drawing
XD = 1.45                      # the x of the upright lever arm
YD = -0.35                     # the y of the level lever arm

ALT = ("A ladder by itself, leaning to the right at 70 degrees to the level, with a small circle and a dot at its "
       "foot that marks the axis. The angle between the ladder and a dashed level line from the foot is marked "
       "theta. Four arrows: from the middle of the ladder a long arrow points down, marked F g; from the foot a long "
       "arrow points up, marked F N; a short arrow along the level starts at the foot and points to the right, toward "
       "the wall, marked F f s; from the top a short arrow points to the left, away from the wall, marked F W. Below "
       "the foot, a double arrow from the foot to the dashed line of the weight is marked L over 2 times cos theta. "
       "On the right, an upright double arrow from the level of the foot to the dashed line of the wall push is "
       "marked L sin theta.")


@figure("s15-09-ladder", size=(2.7, 3.3), alt=ALT)
def ladder_alone(c):
    foot = (0.0, 0.0)
    top, u = ladder(c, foot, LAD_THETA, LAD_LEN)
    mid = 0.5 * LAD_LEN * u
    assert abs(mid[0] - LAD_LEN / 2 * math.cos(math.radians(LAD_THETA))) < 1e-12
    # the construction lines: the line of the weight, the level of the foot and the line of the wall push
    c.segment((mid[0], mid[1] - UPDOWN), (mid[0], YD - 0.03), dash="dashed", color="muted", width=style.CONSTR)
    c.segment((0.0, -0.07), (0.0, YD - 0.03), dash="dashed", color="muted", width=style.CONSTR)
    c.segment((ACROSS + 0.02, 0.0), (XD + 0.1, 0.0), dash="dashed", color="muted", width=style.CONSTR)
    c.segment(tuple(top), (XD + 0.1, top[1]), dash="dashed", color="muted", width=style.CONSTR)
    ph.dimension(c, (0.0, YD), (mid[0], YD), r"(L/2)\cos\theta", offset=-0.001, ext=False)
    ph.dimension(c, (XD, 0.0), (XD, top[1]), r"L\sin\theta", offset=-0.001, ext=False)
    c.angle(foot, (1.0, 0.0), tuple(top), r"\theta", r=16)
    # the four forces, at their points
    ph.force(c, mid, (0.0, -UPDOWN), "F_g", kind="weight", pos="right")
    ph.force(c, foot, (0.0, UPDOWN), "F_N", kind="normal", pos="left")
    assert ACROSS + 0.05 < mid[0]                   # the friction arrow ends short of the line of the weight
    ph.force(c, foot, (ACROSS, 0.0), "F_{f,s}", kind="friction", at=0.6, pos="below")
    ph.force(c, top, (-ACROSS, 0.0), "F_W", kind="normal", pos="above")
    axis_mark(c, foot, r=0.06)

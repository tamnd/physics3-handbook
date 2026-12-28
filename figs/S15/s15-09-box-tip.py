"""S15, Chapter 9, fig:trq-box-tip (ex:trq-box-tip). A uniform box 0.40 m wide and 1.0 m high (_s15_09d.BOX_W,
BOX_H), drawn in metres, both panels at one scale. (a) The box tilted about its bottom right edge to its tipping
angle, 21.8 degrees (BOX_DEG): the weight F_g acts at the centre, and its dashed line goes on through the edge, which
carries the axis mark. The angle theta between the upright through the edge and the side of the box is marked. (b)
The box upright, pushed level at its top left edge by F, toward the right, as it starts to tip about its bottom right
edge (the axis mark). Dashed lines and double arrows give the lever arms about the edge: h = 1.0 m for the push and
w/2 = 0.20 m for the weight. The floor then pushes only at that edge, so its normal force and friction pass through
the axis and have no torque; they are not drawn. The arrows are not to scale: F is 0.20 of F_g.
"""

from _s15_09a import axis_mark
from _s15_09d import BOX_DEG, BOX_H, BOX_W, turn

from phb.figlib import figure, style
from phb.figlib import physics as ph

WT = 0.3           # the length of the weight arrow
PUSH = 0.45        # the length of the push arrow
VA = (-0.6, 0.6, -0.15, 1.35)
VB = (-1.05, 0.4, -0.15, 1.35)

ALT = ("Two panels drawn to the same scale, each with a tall box on a floor. (a) The box is tilted to the right, "
       "standing on its bottom right edge, which carries a small circle with a dot. A centre of mass sign sits at "
       "the middle of the box, an arrow marked F g points straight down from it, and a dashed line goes on from the "
       "arrow down to the edge. The angle between the upright through the edge and the right side of the box is "
       "marked theta. (b) The box stands upright, with a small circle and a dot at its bottom right edge. An arrow "
       "marked F ends at the top left corner and pushes to the right. An arrow marked F g points down from the "
       "middle. On the right, an upright double arrow from the floor to the level of the top is marked h. Above the "
       "box, a double arrow from the line of the weight to the right side is marked w over 2.")


def box(c, deg):
    """The box turned by deg degrees (clockwise) about its bottom right edge at the origin; gives the centre."""
    pts = [turn(p, -deg) for p in ((-BOX_W, 0.0), (0.0, 0.0), (0.0, BOX_H), (-BOX_W, BOX_H))]
    c.polygon(pts, fill="light", color="ink", width=style.CURVE)
    return turn((-BOX_W / 2, BOX_H / 2), -deg), pts


@figure("s15-09-box-tip", size=(3.6, 2.2), panels=2, ratios=(VA[1] - VA[0], VB[1] - VB[0]), alt=ALT)
def box_tip(a, b):
    a.caption = "at the tipping angle"
    a.view(*VA)
    ph.ground(a, VA[0] + 0.05, VA[1] - 0.05, 0.0)
    cm, pts = box(a, BOX_DEG)
    assert abs(cm[0]) < 1e-12                       # the line of the weight passes through the edge
    tip = ph.force(a, cm, (0.0, -WT), "F_g", kind="weight", pos="left")
    a.segment((0.0, tip[1]), (0.0, 0.05), dash="dashed", color="muted", width=style.CONSTR)
    a.angle((0.0, 0.0), pts[2], (0.0, 0.5), r"\theta", r=26)
    ph.cm_mark(a, cm, r=0.045)
    axis_mark(a, (0.0, 0.0), r=0.035)

    b.caption = "pushed at the top"
    b.view(*VB)
    ph.ground(b, VB[0] + 0.05, VB[1] - 0.05, 0.0)
    cm, pts = box(b, 0.0)
    b.segment((cm[0], cm[1] + 0.05), (cm[0], BOX_H + 0.16), dash="dashed", color="muted", width=style.CONSTR)
    b.segment((0.0, BOX_H), (0.0, BOX_H + 0.16), dash="dashed", color="muted", width=style.CONSTR)
    b.segment((0.0, BOX_H), (0.25, BOX_H), dash="dashed", color="muted", width=style.CONSTR)
    ph.dimension(b, (cm[0], BOX_H + 0.15), (0.0, BOX_H + 0.15), "w/2", offset=0.001, ext=False)
    ph.dimension(b, (0.15, 0.0), (0.15, BOX_H), "h", offset=-0.001, ext=False)
    ph.force(b, cm, (0.0, -WT), "F_g", kind="weight", pos="below")
    ph.force(b, (-BOX_W - PUSH, BOX_H), (PUSH, 0.0), "F", kind="push", at=0.0, pos="left")
    ph.cm_mark(b, cm, r=0.045)
    axis_mark(b, (0.0, 0.0), r=0.035)

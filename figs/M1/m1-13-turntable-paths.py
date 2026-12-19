"""M1, Chapter 13, fig:turntable-paths. A merry-go-round of radius 2.0 m turns anticlockwise at 1.0 rad/s. A ball
leaves the centre at 3.0 m/s toward a friend on the rim. (a) In the frame of the ground the ball moves on a straight
line; it reaches the rim after 0.667 s, when the friend has moved 38.2 degrees round. (b) In the frame of the
merry-go-round the ball curves to the right of the friend. Dots every 1/12 s."""

import math

from phb.figlib import WIDE, figure, style, tint

from _m1_13 import MGR_R, MGR_T, MGR_W, mgr_ground, mgr_rotating, person, rot

ALT = ("Two views of a merry-go-round from above, turning anticlockwise. Left, the frame of the ground: the ball goes "
       "on a straight line from the centre to the rim, with equally spaced dots, while the friend on the rim moves "
       "a little more than a tenth of a turn anticlockwise and is not there when the ball arrives. Right, the frame "
       "of the merry-go-round: the friend stays still, and the dots of the ball bend clockwise, to the right, and "
       "reach the rim 1.33 metres away from the friend.")

N = 8


def disc(c):
    c.circle((0, 0), MGR_R, color="ink", width=style.VECTOR, fill=tint("muted", 0.9))
    c.point((0, 0), r=1.4)


@figure("m1-13-turntable-paths", size=(WIDE, 2.4), panels=2, share=True, alt=ALT)
def paths(a, b):
    assert abs(MGR_T * MGR_W - math.radians(38.2)) < 0.001
    disc(a)
    a.arc((0, 0), MGR_R + 0.25, 95, 145, color="ink", width=style.CTRL, arrow="->")
    a.label(rot((MGR_R + 0.25, 0), math.radians(120)), "\\boldsymbol{\\Omega}", pos="above left")
    end = mgr_ground(MGR_T)
    a.segment((0, 0), end, color="accent", width=style.CTRL, dash="dashed")
    for i in range(N + 1):
        a.point(mgr_ground(MGR_T * i / N), color="accent", r=1.9)
    f0 = (MGR_R, 0.0)
    f1 = rot(f0, MGR_W * MGR_T)
    a.point(f0, color="ink", hollow=True, r=2.6)
    a.point(f1, color="ink", r=2.6)
    a.arc((0, 0), MGR_R, 0, math.degrees(MGR_W * MGR_T), color="ink", width=1.2, arrow="->")
    a.label(f1, "\\text{friend}", pos="above right")
    a.caption = "frame of the ground"
    disc(b)
    pts = [mgr_rotating(MGR_T * i / 60) for i in range(61)]
    b.curve(pts, width=style.CTRL, dash="dashed")
    for i in range(N + 1):
        b.point(mgr_rotating(MGR_T * i / N), color="accent", r=1.9)
    b.point(f0, color="ink", r=2.6)
    b.label(f0, "\\text{friend}", pos="above right")
    land = math.degrees(math.atan2(mgr_rotating(MGR_T)[1], mgr_rotating(MGR_T)[0]))
    b.arc((0, 0), MGR_R + 0.2, land, 0, color="ink", width=style.CTRL, arrow="<->")
    b.label(rot((MGR_R + 0.2, 0), math.radians(land / 2)), "1.33\\ \\mathrm{m}", pos="right")
    b.caption = "frame of the merry-go-round"

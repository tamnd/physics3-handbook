"""M1, Chapter 13, problem figure fig:exr-merry-go-round-aim. A merry-go-round of radius 2.0 m turns anticlockwise at
1.0 rad/s. A child at the centre wants to throw a ball at 3.0 m/s, along the ground, to a friend on the rim. In which
direction, against the line to the friend, must the child aim?"""

import math

from phb.figlib import HALF, figure, style, tint

from _m1_13 import MGR_R, rot

ALT = ("A disc seen from above turns anticlockwise. A child stands at the centre and a friend on the rim to the right. "
       "A dashed line goes from the child to the friend; a second dashed line, the line of the throw, leaves the "
       "child at an unknown angle beta from it.")


@figure("m1-13-exr-merry-go-round-aim", size=(HALF, 2.4), alt=ALT)
def aim(c):
    c.circle((0, 0), MGR_R, color="ink", width=style.VECTOR, fill=tint("muted", 0.9))
    c.arc((0, 0), MGR_R + 0.25, 95, 145, color="ink", width=style.CTRL, arrow="->")
    c.label(rot((MGR_R + 0.25, 0), math.radians(120)), "\\boldsymbol{\\Omega}", pos="above left")
    f = (MGR_R, 0.0)
    c.helper((0, 0), f)
    d = rot((MGR_R * 0.95, 0.0), math.radians(38))
    c.arrow((0, 0), d, color="accent", width=style.CTRL, dash="dashed")
    c.angle((0, 0), f, d, "\\beta", r=20)
    c.point((0, 0), "\\text{child}", pos="below")
    c.point(f, "\\text{friend}", pos="right", r=2.6)

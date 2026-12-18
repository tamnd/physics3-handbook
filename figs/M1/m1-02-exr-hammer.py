"""M1, Chapter 2, fig:exr-hammer.

The circle of the ball of a hammer seen from above, the release point R, and three paths after the release: A along
the tangent at R, B on a curve that goes on bending, C along the radius. The answer of the exercise is A.
"""

import math

import numpy as np

from phb.figlib import HALF, figure

RC = 1.2
TR = math.radians(-60)
RH = np.array([math.cos(TR), math.sin(TR)])
TH = np.array([-math.sin(TR), math.cos(TR)])

ALT = ("Seen from above, a dashed circle about a thrower in the middle. The ball goes round counterclockwise and is "
       "released at a point on the lower right. Three lines leave this point: A goes straight along the tangent, B "
       "curves on round the circle and away, C goes straight out along the radius.")


@figure("m1-02-exr-hammer", size=(HALF, 2.4), alt=ALT)
def hammer(c):
    o = np.array([0.0, 0.0])
    c.circle(o, RC, color="muted", width=0.6, dash="dashed")
    c.point(o, None, r=2.0)
    c.arc(o, RC + 0.25, -150, -100, color="muted", width=0.5, arrow="->")
    p = RC * RH
    c.segment(o, p, color="muted", width=0.5)
    c.arrow(p, p + 2.0 * TH, color="accent", width=1.0, label="A", pos="right")
    bend = [p + RC * 0.0]
    for k in range(1, 40):
        s = k / 39
        ang = TR + s * math.radians(70)
        rad = RC + 0.9 * s * s
        bend.append(rad * np.array([math.cos(ang), math.sin(ang)]))
    c.curve(bend, color="muted", width=1.0)
    c.label(bend[-1], "B", pos="above")
    c.arrow(p, p + 1.5 * RH, color="ink", width=1.0, label="C", pos="below")
    c.point(p, "R", pos="left")

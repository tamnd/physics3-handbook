"""M2, Chapter 5, fig:chn-sine-identity. The unit circle with radii at (j - 1)theta, j theta and (j + 1)theta
(theta = 35 degrees, j theta = 75 degrees here). The heights of their tips are u_{j-1}, u_j, u_{j+1}. The outer two
radii add up to a vector along the middle radius of length 2 cos theta, so u_{j+1} + u_{j-1} = 2 cos theta u_j."""

import math

from phb.figlib import FULL, figure, style

ALT = ("A unit circle with horizontal and vertical axes. Three radii leave the centre, at three angles a step theta "
       "apart; the step theta is marked twice. Dashed vertical lines drop from the tips of the radii to the "
       "horizontal axis, marked u j minus 1, u j and u j plus 1. Two dashed lines from the tips of the outer radii "
       "complete a parallelogram. The sum of the two outer radii is a longer arrow along the "
       "middle radius, past the circle, marked 2 cos theta.")

TH, MID = 35.0, 75.0


def at(deg, r=1.0):
    t = math.radians(deg)
    return (r * math.cos(t), r * math.sin(t))


@figure("m2-05-sine-identity", size=(FULL * 0.7, 3.3), alt=ALT)
def sine_identity(c):
    c.view(-1.3, 1.35, -0.45, 1.85)
    c.path([(-1.2, 0), (1.25, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0, -0.4), (0, 1.8)], color="ink", width=style.AXIS, arrow="->")
    c.arc((0, 0), 1.0, -25, 205, color="muted", width=style.CONSTR)
    O = (0, 0)
    pa, pj, pb = at(MID - TH), at(MID), at(MID + TH)
    s = (pa[0] + pb[0], pa[1] + pb[1])
    c.arrow(O, s, color="accent", width=style.CURVE)
    c.label(at(MID, 1.45), r"2\cos\theta", pos="right", color="accent")
    for p in (pa, pb):
        c.arrow(O, p, color="ink")
    c.arrow(O, pj, color="ink", width=style.CURVE)
    c.path([pa, s], color="muted", width=style.CTRL, dash="dashed")
    c.path([pb, s], color="muted", width=style.CTRL, dash="dashed")
    for p, name, pos in ((pa, "u_{j-1}", "right"), (pj, "u_j", "right"), (pb, "u_{j+1}", "left")):
        c.path([(p[0], 0), p], color="muted", width=style.CTRL, dash="dashed")
        c.label((p[0], p[1] * 0.45), name, pos=pos)
    c.angle(O, at(MID - TH), at(MID), r=14, label=r"\theta")
    c.angle(O, at(MID), at(MID + TH), r=20, label=r"\theta")
    c.label((1.0, 0), "1", pos="below")

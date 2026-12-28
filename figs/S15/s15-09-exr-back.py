"""S15, Chapter 9, fig:trq-exr-back (exr:trq-back). The model of a back bent level to lift a box, seen from the side
with the head on the right: a level bar that turns about the base of the spine (the axis mark on the left). The weight
of the upper body acts 0.30 m from the axis, the weight of the box 0.60 m from it, and the back muscles pull 0.45 m
from it, toward the hips, along a line at 12 degrees to the bar (BK_* of _s15_09c.py). In the drawing 1 unit is 1 m
along the bar; the arrows are not to scale.
"""

import math

from _s15_09b import axis_mark, bar
from _s15_09c import BK_ANG, BK_RB, BK_RM, BK_RU

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (BK_RU, BK_RB, BK_RM, BK_ANG) == (0.30, 0.60, 0.45, 12.0)

ALT = ("A level bar seen from the side, with a small circle and a dot at its left end, the base of the spine. A short "
       "arrow marked upper body points down from the bar. Further right, a box hangs from the bar, and an arrow "
       "marked box points down from it. Between them, an arrow marked muscles starts on the bar and points to the "
       "left and a little up, at an angle marked 12 degrees to the bar. Below, three double arrows from the left end "
       "mark the distances 0.30 m, 0.45 m and 0.60 m.")

T = 0.022          # the thickness of the bar
YR = (-0.2, -0.27, -0.34)   # the rows of the distances
LM = 0.27          # the length of the arrow of the muscles


@figure("s15-09-exr-back", size=(4.1, 2.17), alt=ALT)
def back(c):
    bar(c, -0.02, 0.78, T / 2, t=T)
    axis_mark(c, (0.0, 0.0), r=0.011)
    a = math.radians(BK_ANG)
    p = (BK_RM, T / 2)
    q = (BK_RM - LM * math.cos(a), T / 2 + LM * math.sin(a))
    ph.force(c, p, (q[0] - p[0], q[1] - p[1]), r"\text{muscles}", kind="tension", pos="above")
    c.path([p, (BK_RM - 0.26, T / 2)], color="muted", width=style.CONSTR, dash="dotted")
    c.angle(p, q, (BK_RM - 0.26, T / 2), None, r=53.0)
    m = math.radians(180.0 - BK_ANG / 2)    # the bisector of the angle, where the gap is wide enough
    c.label((BK_RM + 0.22 * math.cos(m), T / 2 + 0.22 * math.sin(m)), r"12^\circ", pos="center")
    ph.force(c, (BK_RU, -T / 2), (0.0, -0.12), r"\text{upper body}", kind="weight", pos="left")
    c.segment((BK_RB, -T / 2), (BK_RB, -0.035), color="ink", width=style.VECTOR)
    c.polygon([(BK_RB - 0.035, -0.035), (BK_RB + 0.035, -0.035), (BK_RB + 0.035, -0.09), (BK_RB - 0.035, -0.09)],
              fill="light", color="ink", width=style.VECTOR)
    ph.force(c, (BK_RB, -0.09), (0.0, -0.1), r"\text{box}", kind="weight", pos="right")
    for x, y0 in ((0.0, -0.015), (BK_RU, -0.15), (BK_RM, -T / 2 - 0.005), (BK_RB, -0.2)):
        y1 = {0.0: YR[2], BK_RU: YR[0], BK_RM: YR[1], BK_RB: YR[2]}[x] - 0.02
        c.segment((x, y0), (x, y1), dash="dashed", color="muted", width=style.CONSTR)
    ph.dimension(c, (0.0, YR[0]), (BK_RU, YR[0]), r"0.30\,\mathrm{m}", offset=-0.001, ext=False)
    ph.dimension(c, (0.0, YR[1]), (BK_RM, YR[1]), r"0.45\,\mathrm{m}", offset=-0.001, ext=False)
    ph.dimension(c, (0.0, YR[2]), (BK_RB, YR[2]), r"0.60\,\mathrm{m}", offset=-0.001, ext=False)
    c.view(-0.08, 0.86, -0.4, 0.1)

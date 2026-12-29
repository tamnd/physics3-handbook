"""S15, Chapter 12, fig:amo-point (01, eq:amo-point). Two views from above, no numbers. (a) A small body of mass m
on a dashed circle of radius r about an axis seen end on; its velocity v is along the circle, at right angles to the
radius, and a curved arrow near the axis marks the counterclockwise turn. (b) A small body moves to the left along a
dashed straight line that passes above a point O. A thin line r runs from O to the body; the lever arm r_perp runs
from O at right angles to the line, with a right-angle mark where it meets the line. A faint copy of the body, later
on the line, with a faint line from O, shows that r changes while r_perp does not.
"""

import numpy as np
from _s15_12a import axis_mark, turn_arrow, unit

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("Two panels, seen from above. (a) On a circle: a small round body, labelled m, sits on a dashed circle round "
       "an axis seen end on, a small circle with a dot. The distance from the axis to the body is marked r. An arrow, "
       "labelled v, starts at the body and points along the circle, at right angles to r. A curved arrow near the "
       "axis turns counterclockwise. (b) In a straight line: a small round body, labelled m, moves to the left along "
       "a dashed straight line, with an arrow labelled v. The line passes above a point labelled O. A thin line, "
       "labelled r, runs from O to the body. A second line, labelled r perpendicular, runs straight up from O and "
       "meets the dashed line at a right angle. A faint copy of the body further to the left has a faint line from O.")

R = 0.9
A = 40.0                                          # the place of the body on the circle, degrees
H = 0.75                                          # (b) the height of the line above O
X1, X2 = 1.0, -0.55                               # (b) the body now, and later


@figure("s15-12-point", size=(4.4, 2.0), panels=2, ratios=(1.0, 1.25), alt=ALT)
def point(a, b):
    a.caption = "on a circle"
    b.caption = "in a straight line"

    # (a) on a circle
    a.arc((0.0, 0.0), R, 0, 360, color="muted", width=style.CTRL, dash="dashed")
    body = R * unit(A)
    a.segment((0.0, 0.0), tuple(body), color="muted", width=style.CONSTR)
    ph.dimension(a, (0.0, 0.0), tuple(body), "r", offset=-0.13)
    a.arrow(tuple(body), tuple(body + 0.62 * unit(A + 90)), color="ink", width=style.CURVE, label="v")
    a.right_angle(tuple(body), (0.0, 0.0), tuple(body + unit(A + 90)))
    ph.ball(a, tuple(body), 0.07, fill="muted", k=0.4)
    a.label(tuple(body + 0.07 * unit(A)), "m", pos=A - 15, gap=2.5)
    turn_arrow(a, (0.0, 0.0), 0.28, 70, 200, color="accent")
    axis_mark(a, (0.0, 0.0), 0.045)

    # (b) in a straight line, past a point O
    b.segment((-1.35, H), (1.45, H), color="muted", width=style.CTRL, dash="dashed")
    b.segment((0.0, 0.0), (X2, H), color="light", width=style.CONSTR)
    ph.ball(b, (X2, H), 0.07, fill="light", k=0.4, color="muted")
    b.segment((0.0, 0.0), (X1, H), color="ink", width=style.CONSTR)
    b.label((X1 * 0.55, H * 0.55), "r", pos="below right", gap=2.0)
    b.segment((0.0, 0.0), (0.0, H), color="ink", width=style.CONSTR)
    b.right_angle((0.0, H), (0.0, 0.0), (1.0, H))
    b.label((0.0, H * 0.45), r"r_\perp", pos="left", gap=2.5)
    b.arrow((X1, H), (X1 - 0.55, H), color="ink", width=style.CURVE)
    b.label((X1 - 0.40, H), "v", pos="above", gap=3.0)
    ph.ball(b, (X1, H), 0.07, fill="muted", k=0.4)
    b.label((X1 + 0.07, H), "m", pos="right", gap=2.5)
    b.point((0.0, 0.0), r=2.0)
    b.label((0.0, 0.0), "O", pos="below", gap=3.0)

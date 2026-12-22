"""B1, Chapter 1, fig:kck-predict. The question of the opening: a ball seen from above moves up the page and spins
about a vertical axis, against the turn of the hands of a clock. Three paths A (to the left), B (straight) and C (to
the right) are offered. The paths are drawn, not computed: A and C are arcs of circles of the same radius."""

import math

from phb.figlib import figure, tint

R_BALL, LEN, RAD = 0.22, 1.8, 1.9

ALT = ("A ball seen from above at the bottom, with an arrow up the page for its motion and a curved arrow round it "
       "against the turn of the hands of a clock for its spin. Three paths leave the ball: A bends to the left, B goes "
       "straight up and C bends to the right.")


def arc_path(side):
    pts = []
    for k in range(41):
        t = LEN / RAD * k / 40
        pts.append((side * RAD * (1 - math.cos(t)), R_BALL + 0.1 + RAD * math.sin(t)))
    return pts


@figure("b1-01-predict", size=(3.0, 2.2), alt=ALT)
def predict(c):
    c.circle((0, 0), R_BALL, color="ink", fill=tint("muted", 0.9))
    c.arc((0, 0), R_BALL + 0.12, 200, 340, color="accent", arrow="->")
    c.arc((0, 0), R_BALL + 0.12, 20, 160, color="accent")
    c.label((R_BALL + 0.12, -0.25), r"\omega", pos="right", color="accent")
    for side, name in ((-1, "A"), (0, "B"), (1, "C")):
        pts = arc_path(side) if side else [(0, R_BALL + 0.1), (0, R_BALL + 0.1 + LEN)]
        c.path(pts, color="ink", dash="dashed")
        c.label(pts[-1], name, pos="above")
    c.arrow((-0.75, -0.45), (-0.75, 0.15), color="ink", label=r"\vec v", pos="left")

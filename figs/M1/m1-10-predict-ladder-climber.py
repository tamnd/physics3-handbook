"""M1, Chapter 10, fig:predict-ladder-climber. The Predict question: the same ladder, at the same angle (65 degrees),
on a rough floor against a smooth wall, with a person on the bottom rung (left) and near the top (right)."""

import math

from _m1_10 import GROUND, add, ground, mul, person, polar, wall

from phb.figlib import WIDE, figure, style

ANG = 65.0
LEN = 2.4
U = polar(1, 180 - ANG)   # from the top of the ladder down to its foot is -U; the ladder rises along (-U)

ALT = ("Two drawings of the same ladder, which leans at the same angle on a floor against a wall on the right. The "
       "wall is marked smooth and the floor rough. On the left a person stands on the bottom rung. On the right the "
       "same person stands near the top of the ladder. Between the drawings is a question mark.")


def scene(c, x0, s):
    xw = x0 + LEN * math.cos(math.radians(ANG)) + 0.1
    foot = (xw - LEN * math.cos(math.radians(ANG)), 0.0)
    top = (xw, LEN * math.sin(math.radians(ANG)))
    ground(c, x0 - 0.3, xw, 0.0, step=0.2, depth=0.12, color=GROUND)
    wall(c, xw, 0.0, top[1] + 0.3, step=0.2, depth=0.12, side=1)
    u = polar(1, ANG)
    n = polar(0.07, ANG + 90)
    foot, top = add(foot, n), add(top, n)    # the lower rail touches the floor and the wall
    c.segment(add(foot, n), add(top, n), color="ink", width=style.CURVE)
    c.segment(add(foot, mul(-1, n)), add(top, mul(-1, n)), color="ink", width=style.CURVE)
    k = 0.2
    while k < LEN:
        p = add(foot, mul(k, u))
        c.segment(add(p, n), add(p, mul(-1, n)), color="ink", width=style.VECTOR)
        k += 0.3
    rung = add(foot, mul(s, u))
    person(c, add(rung, (0.02, 0.0)), h=0.85, lean=0.1, arms="forward")
    c.text((xw + 0.17, top[1] + 0.05), "smooth", pos="right", color="mutedtext")
    c.text((x0 - 0.2, -0.15), "rough", pos="below right", color="mutedtext")
    return xw


@figure("m1-10-predict-ladder-climber", size=(WIDE, 2.5), alt=ALT)
def predict(c):
    xw = scene(c, 0.0, 0.2)
    scene(c, xw + 1.3, 1.7)
    c.label((xw + 0.85, 1.2), "?", pos="center", size="Large")

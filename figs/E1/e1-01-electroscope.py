"""E1, Chapter 1, fig:chg-electroscope. The foil electroscope: neutral, charged, and with a charged rod near.

A metal ball on a metal rod through an insulating stopper into a glass jar, with two foil leaves at the bottom of the
rod. (a) Neutral: the leaves hang together. (b) Charged negative by contact: minus signs on the ball and on both
leaves, and the leaves spread. (c) A negative rod above the ball, not touching: two plus signs on the ball and one minus
sign on each leaf, so the total charge is zero, and the leaves spread.
"""

import math

from _e1_01 import rod, sign

from phb.figlib import FULL, figure, style, tint

TOP = 1.15         # the centre of the ball
RB = 0.22          # the radius of the ball
JOINT = -0.9       # where the leaves hang from the rod
LEAF = 0.85        # the length of a leaf


def leaf_tip(angle):
    a = math.radians(angle)
    return (math.sin(a) * LEAF, JOINT - math.cos(a) * LEAF)


def scope(c, angle, ball=0, leaves=0):
    """angle: the angle of each leaf from the vertical; ball, leaves: the signs on the ball and on each leaf."""
    c.rounded_rect(-1.0, -2.05, 1.0, 0.0, 0.3, color="muted", width=style.VECTOR, fill=tint("series3", 0.94))
    c.polygon([(-0.32, -0.05), (0.32, -0.05), (0.26, 0.28), (-0.26, 0.28)], color="ink", width=style.CTRL,
              fill=tint("series2", 0.6))
    c.segment((0, TOP - RB), (0, JOINT), color="ink", width=1.6)
    c.circle((0, TOP), RB, color="ink", width=style.VECTOR, fill=tint("muted", 0.8))
    for s in (-1, 1):
        tip = leaf_tip(s * angle) if angle else (s * 0.05, JOINT - LEAF)
        c.path([(0, JOINT), tip], color="series2", width=2.2)
        if leaves:
            m = ((tip[0]) * 0.55 + s * 0.17, JOINT + (tip[1] - JOINT) * 0.55)
            sign(c, m, leaves)
    if ball:
        sign(c, (-0.11, TOP + 0.02), ball, size="scriptsize")
        sign(c, (0.11, TOP + 0.02), ball, size="scriptsize")


ALT = ("Three panels of a foil electroscope: a metal ball on a rod through an insulating stopper into a jar, with "
       "two thin leaves at the bottom. Panel a: neutral, the leaves hang together. Panel b: charged by contact with "
       "negative charge, the leaves carry negative charge and spread. Panel c: a negative rod is held near the ball "
       "without touching; the ball becomes positive, the leaves become negative and spread, though the whole "
       "electroscope is neutral.")


@figure("e1-01-electroscope", size=(FULL, 2.2), panels=3, alt=ALT)
def electroscope(a, b, c):
    for cv in (a, b, c):
        cv.segment((0, 2.15), (0, 2.16), color="white", width=0.1)    # the same height in each panel
    scope(a, 0)
    a.text((1.05, TOP), "metal ball", pos="right", size="footnotesize")
    a.text((0.55, 0.45), "insulator", pos="right", size="footnotesize")
    a.segment((0.53, 0.45), (0.3, 0.2), color="muted", width=style.CONSTR)
    a.text((1.15, -1.55), "leaves", pos="right", size="footnotesize")
    a.segment((1.13, -1.55), (0.12, -1.55), color="muted", width=style.CONSTR)
    a.segment((1.02, TOP), (RB + 0.05, TOP), color="muted", width=style.CONSTR)
    a.caption = "neutral"
    scope(b, 28, ball=-1, leaves=-1)
    b.caption = "charged"
    scope(c, 22, ball=1, leaves=-1)
    rod(c, -0.8, 1.75, 0.8, 2.05, -1, n=5)
    c.caption = "rod near"

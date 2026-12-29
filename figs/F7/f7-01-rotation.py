"""F7, Chapter 1, fig:rdp-rotation, Section 5 (people and their reasons). Ptolemy's argument against a turning Earth,
after Halma's translation (Ptolemy 1813, pp. 19 to 20). The Earth is seen from above its north pole, so it turns
counterclockwise. At the top of the circle the ground then moves to the left, which is east; a cloud or a thrown
ball that did not share the motion would be left behind, and would seem to move to the right, which is west."""

import math

from phb.figlib import figure, tint

ALT = ("A circle for the Earth seen from above its north pole, with a curved arrow along its edge, turning "
       "counterclockwise, labelled turns east, once a day. Above the circle a small cloud has a straight arrow "
       "pointing to the right, labelled would fall back west. A small hollow ball thrown straight up from the "
       "surface has the same right-pointing arrow.")

R = 1.0


def cloud(c, x, y):
    for dx, dy, r in [(-0.16, 0.0, 0.11), (0.0, 0.05, 0.14), (0.16, 0.0, 0.11), (0.0, -0.04, 0.10)]:
        c.circle((x + dx, y + dy), r, color=None, fill=tint("muted", 0.55))


@figure("f7-01-rotation", size=(3.2, 2.7), alt=ALT)
def rotation(c):
    c.circle((0, 0), R, color="ink", width=0.8, fill=tint("muted", 0.85))
    # the turn: counterclockwise along the lower edge, from 210 to 330 degrees
    c.arc((0, 0), R + 0.12, 210, 330, color="accent", width=1.4, arrow="->")
    c.text((0, -R - 0.2), "turns east, once a day", pos="below", gap=1, color="accent")
    # a thrown ball, straight up from the top of the ground, and its lag to the right (west)
    top = (math.cos(math.radians(100)) * R, math.sin(math.radians(100)) * R)
    ball = (top[0], top[1] + 0.22)
    c.segment(top, (ball[0], ball[1] - 0.05), color="muted", width=0.5, dash="dashed")
    c.circle(ball, 0.05, color="ink", width=0.8, fill="white")
    c.arrow((ball[0] + 0.1, ball[1]), (ball[0] + 0.55, ball[1]), color="ink", width=1.0)
    # a cloud higher up, with the same lag
    cy = R + 0.62
    cloud(c, top[0] - 0.05, cy)
    c.arrow((top[0] + 0.22, cy), (top[0] + 0.67, cy), color="ink", width=1.0)
    c.text((top[0] + 0.69, cy), "would fall back west", pos="right", gap=2)
    c.view(-1.25, 1.95, -1.5, 1.9)

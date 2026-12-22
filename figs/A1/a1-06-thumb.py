"""A1, Chapter 6, fig:dst-thumb. The thumb at arm's length against a far wall, seen from above with the two eyes.

Each eye sees the thumb along its own line, and the two lines meet the wall at two places: the thumb jumps when you
close one eye and open the other. The two lines meet at the thumb at the angle theta, the parallax of the thumb for
the baseline b between the eyes. The text takes b = 6.4 cm and d = 60 cm, so theta = b/d = 0.107 rad = 6.1 degrees;
the drawing widens b to show the angle, so it is not to scale.
"""

import math

import _a1_06 as k
from phb.figlib import WIDE, figure, style

B_CM, D_CM = 6.4, 60.0                     # the baseline between the eyes and the distance to the thumb, in the text
THETA = math.degrees(B_CM / D_CM)
assert abs(THETA - 6.1) < 0.05
EYE_Y = 0.32                               # half the baseline in the drawing
THUMB_X, WALL_X = 2.2, 5.6

ALT = ("A view from above of two eyes on the left, a thumb in front of the face, and a far wall on the "
       "right. A line from the left eye through the thumb meets the wall below the middle, and a line from the right "
       "eye through the thumb meets the wall above the middle, where two pale copies of the thumb are drawn. The two "
       "lines cross at the thumb at the angle theta. A brace marks the baseline b between the eyes and another the "
       "distance d from the eyes to the thumb. The figure is not to scale.")


def hit(y_eye: float) -> float:
    """Where the line from the eye at height y_eye through the thumb at (THUMB_X, 0) meets the wall."""
    return y_eye * (1 - WALL_X / THUMB_X)


@figure("a1-06-thumb", size=(WIDE, 1.9), alt=ALT)
def thumb(c):
    # the head from above, looking to the right (+x): the left eye is at +y
    for y in (EYE_Y, -EYE_Y):
        c.circle((0.0, y), 0.07, color="ink", width=style.VECTOR, fill="white")
        c.point((0.03, y), color="ink", r=1.3)
    c.text((0.0, EYE_Y + 0.07), "left eye", pos="above", gap=2)
    c.text((0.0, -EYE_Y - 0.07), "right eye", pos="below", gap=2)
    # the wall
    c.path([(WALL_X, -1.3), (WALL_X, 1.3)], color="ink", width=1.2)
    for i in range(14):
        y = -1.3 + 2.6 * i / 13
        c.path([(WALL_X, y), (WALL_X + 0.1, y - 0.07)], color="muted", width=style.CONSTR)
    c.text((WALL_X + 0.12, 1.2), "far wall", pos="right", gap=2)
    # the lines of sight and the two places on the wall
    for y_eye, name in ((EYE_Y, "seen by the left eye"), (-EYE_Y, "seen by the right eye")):
        h = hit(y_eye)
        c.path([(0.07, y_eye), (WALL_X, h)], color="accent", width=style.VECTOR)
        c.rounded_rect(WALL_X - 0.14, h - 0.09, WALL_X - 0.02, h + 0.09, 0.04, color="accent", width=0.5,
                       fill="accent!25")
        c.text((WALL_X - 0.16, h), name, pos="left", gap=3, halo=True)
    # the thumb, seen from above
    c.rounded_rect(THUMB_X - 0.07, -0.1, THUMB_X + 0.07, 0.1, 0.05, color="ink", width=style.VECTOR, fill="ink!15")
    c.text((THUMB_X, -0.12), "thumb", pos="below", gap=12)
    c.angle((THUMB_X, 0.0), (0.0, EYE_Y), (0.0, -EYE_Y), label=r"\theta", r=22)
    c.brace((-0.12, -EYE_Y), (-0.12, EYE_Y), "b")
    c.brace((0.0, -1.0), (THUMB_X, -1.0), "d")
    c.path([(0.0, -0.62), (0.0, -1.05)], color="muted", width=style.CONSTR, dash="dashed")
    c.path([(THUMB_X, -0.12), (THUMB_X, -1.05)], color="muted", width=style.CONSTR, dash="dashed")
    k.not_to_scale(c, (3.9, -1.15))

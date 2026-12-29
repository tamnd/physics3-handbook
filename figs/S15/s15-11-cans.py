"""S15, Chapter 11, fig:moi-cans (02, the full can). Two full cans seen end on, each rolling to the right on level
ground, with an arrow v over it and a curved arrow in the accent beside its wall for the clockwise turn of the wall.
(a) A thin drink: inside, a straight arrow to the right, since the drink barely turns and slides along with the can
over a short run. (b) Thick soup: inside, a curved clockwise arrow, since the soup turns with the wall.
"""

from phb.figlib import figure, style
from phb.figlib.tikz import tint

R = 0.5
C = (0.0, R)

ALT = ("Two panels, each with a round can seen end on, standing on a ground line, with an arrow labelled v over it "
       "that points right. Beside the right side of each can, a curved arrow in colour turns clockwise round the "
       "wall. (a) Thin drink: the can is filled with a light colour, and inside it a straight arrow points right. "
       "The words under it read: the drink slides along. (b) Thick soup: the can is filled with a darker colour, "
       "and inside it a curved arrow turns clockwise. The words under it read: the soup turns too.")


def can(c, fill, words):
    c.segment((-0.8, 0.0), (0.8, 0.0), color="ink", width=style.VECTOR)
    c.circle(C, R, color=None, fill=fill)
    c.circle(C, R, color="ink", width=style.CURVE)
    c.circle(C, 0.93 * R, color="ink", width=style.CTRL)
    c.arc(C, 1.18 * R, -50, 50, arrow="<-", color="accent", width=style.VECTOR)
    c.arrow((-0.25, 2 * R + 0.14), (0.25, 2 * R + 0.14), label="v", pos="right")
    c.text((0.0, -0.05), words, pos="below")


@figure("s15-11-cans", size=(4.2, 1.7), panels=2, ratios=(1.0, 1.0), alt=ALT)
def cans(a, b):
    a.caption = "thin drink"
    b.caption = "thick soup"
    can(a, tint("accent", 0.7), "the drink slides along")
    a.arrow((-0.26, R), (0.26, R), color="ink", width=style.VECTOR)
    can(b, tint("accent", 0.4), "the soup turns too")
    b.arc(C, 0.26, -60, 200, arrow="<-", color="ink", width=style.VECTOR)

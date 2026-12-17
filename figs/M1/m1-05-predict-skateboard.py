"""M1, Chapter 5, fig:predict-skateboard. A person on a skateboard is about to throw a heavy ball forward."""

from phb.figlib import HALF, figure

from _m1_05 import ball, ground, person, skateboard

ALT = ("A person stands still on a skateboard on a flat floor and holds a heavy ball out in front. An arrow "
       "shows the throw to the right; question marks ask how the person and the board will move.")


@figure("m1-05-predict-skateboard", size=(HALF, 1.9), alt=ALT)
def predict(c):
    ground(c, -1.6, 3.4, 0.0)
    top = skateboard(c, 0.0, 0.0, w=1.1)
    hand = person(c, 0.0, top, h=2.0, arm=10)
    ball(c, (hand[0] + 0.22, hand[1] + 0.04), 0.22, label="")
    c.arrow((hand[0] + 0.6, hand[1] + 0.04), (hand[0] + 1.9, hand[1] + 0.04), color="accent")
    c.text((hand[0] + 1.25, hand[1] + 0.04), "throw", pos="above", size="footnotesize")
    c.arrow((-0.4, 0.55), (-1.4, 0.55), color="muted", dash="dashed", label="?", pos="above")
    c.arrow((0.4, 0.55), (1.4, 0.55), color="muted", dash="dashed", label="?", pos="above")

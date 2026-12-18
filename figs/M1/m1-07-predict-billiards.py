"""M1, Chapter 7, fig:predict-billiards. A moving billiard ball hits an equal ball at rest a little off centre. The
figure shows only the start: the paths after the collision are the question of the Predict box (Section 7.4 answers
it: the angle is 90 degrees)."""

from _m1_07 import ball

from phb.figlib import WIDE, figure, style, tint

R = 0.3
B = 0.33  # the offset of the line of motion from the centre of the ball at rest (the impact parameter)

ALT = ("A ball on the left moves to the right along a dashed line. A second ball of the same size is at rest on the "
       "right, a little above that line, so that the first ball will hit it off centre. Two question marks on the "
       "right stand for the unknown paths after the collision.")


@figure("m1-07-predict-billiards", size=(WIDE, 1.3), alt=ALT)
def predict(c):
    ball(c, (0, 0), R, label="A", fill=tint("accent", 0.75))
    c.arrow((R + 0.05, 0), (R + 0.95, 0), color="accent", width=style.CURVE, label=r"\mathbf{v}", pos="above")
    c.segment((R + 1.0, 0), (4.2, 0), color="muted", width=style.CTRL, dash="dashed")
    ball(c, (3.2, B), R, label="B")
    c.text((3.2, B + R), "at rest", pos="above", color="mutedtext")
    c.text((4.5, 0.9), "?", pos="center", size="large")
    c.text((4.5, -0.6), "?", pos="center", size="large")

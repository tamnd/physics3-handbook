"""S15, Chapter 3, fig:kpe-predict (the Predict of the opening). Two balls let go from rest, one 2.0 m and the other
4.0 m above the floor (BALL_H and 2 BALL_H of _s15_03a.py), drawn in metres. Each start is a dashed ball with a
dimension line from the floor; near the floor each ball is drawn solid with an open arrow of its velocity, pointing
down and marked with a question mark. The two arrows are drawn the same length on purpose: their lengths are the
question.
"""

from _s15_03a import BALL_H, open_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

R = 0.16                                       # the balls drawn (m)
XA, XB = 1.0, 3.4                              # the lines of the two falls
Y1 = 0.95                                      # the centre of each ball near the floor

ALT = ("Two falls side by side above a level floor. On the left a dashed ball starts 2.0 metres above the floor, and "
       "on the right a dashed ball starts 4.0 metres above it, with a double arrow for each height. Near the floor "
       "each ball is drawn again, solid, with an open arrow pointing down from it, marked with a question mark.")


@figure("s15-03-predict", size=(3.0, 2.5), alt=ALT)
def predict(c):
    ph.ground(c, -0.1, 4.4, 0.0)
    for x, h, xd in ((XA, BALL_H, XA - 0.55), (XB, 2 * BALL_H, XB - 0.55)):
        c.circle((x, h), R, color="muted", width=style.CTRL, dash="dashed")
        c.path([(x, h - R - 0.08), (x, Y1 + R + 0.08)], color="muted", width=style.CONSTR, dash="dotted")
        ph.ball(c, (x, Y1), R)
        open_arrow(c, (x, Y1 - R - 0.04), (x, 0.12), w=0.07, head=0.25)
        c.label((x + 0.1, (Y1 - R + 0.12) / 2), "?", pos="right", gap=3)
        ph.dimension(c, (xd, 0.0), (xd, h), rf"{h:.1f}\,\mathrm{{m}}")

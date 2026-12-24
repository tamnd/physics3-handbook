"""S15, Chapter 3, fig:kpe-ex-ball (ex:kpe-ball). A ball of 0.50 kg let go from rest and its place 2.0 m lower
(BALL_M, BALL_H of _s15_03a.py), drawn in metres with the ball enlarged (radius 0.13 m). The first place is a dashed
ball marked v_0 = 0; a dotted line joins it to the ball below; a dimension line on the left marks 2.0 m between the
centres. At the lower place the weight is a solid arrow down from the centre, and the velocity an open arrow down on
the right of the ball, marked v.
"""

from _s15_03a import BALL_H, open_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

R = 0.13                                       # the ball drawn (m)

ALT = ("A dashed ball at the top is marked v zero equals 0. A dotted line runs straight down to a solid ball 2.0 "
       "metres lower, with a double arrow on the left marked 2.0 m. From the lower ball a solid arrow points down, "
       "marked weight. On the right of the lower ball an open arrow points down, marked v.")


@figure("s15-03-ex-ball", size=(2.6, 2.4), alt=ALT)
def ex_ball(c):
    c.circle((0.0, BALL_H), R, color="muted", width=style.CTRL, dash="dashed")
    c.label((R, BALL_H), "v_0 = 0", pos="right", gap=4)
    c.path([(0.0, BALL_H - R - 0.06), (0.0, R + 0.06)], color="muted", width=style.CONSTR, dash="dotted")
    ph.ball(c, (0.0, 0.0), R)
    tip = ph.force(c, (0.0, 0.0), (0.0, -0.7), kind="weight")
    c.text(tuple(tip), "weight", pos="left", gap=3)
    open_arrow(c, (0.42, 0.05), (0.42, -0.75), w=0.045, head=0.18)
    c.label((0.47, -0.35), "v", pos="right", gap=3)
    ph.dimension(c, (-0.55, 0.0), (-0.55, BALL_H), rf"{BALL_H:.1f}\,\mathrm{{m}}")

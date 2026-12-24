"""F4, Chapter 9, fig:lgd-predict. The question of the opening: a metal ball put into a uniform field.

The ball of radius 1 at the origin, filled light, over the straight field lines y = 0, +-0.75, +-1.5 from x = -2.6 to
2.6, arrows to the right: the field E0 as it was before the ball went in (the ball hides their middle parts). P is
the point (-1, 0), where the field meets the ball head on; Q is the top (0, 1), a quarter of the way round.
"""

from phb.figlib import WIDE, figure, style, tint

YS = (-1.5, -0.75, 0.0, 0.75, 1.5)
X0, X1 = -2.6, 2.6

ALT = ("Five straight horizontal field lines with arrows pointing to the right, labelled E0, and a grey disc, the "
       "metal ball, in the middle of them, hiding their middle parts. The point P is on the left edge of the ball, "
       "where the middle line meets it head on; the point Q is at the top of the ball.")


@figure("f4-09-predict", size=(WIDE, 1.8), alt=ALT)
def predict(c):
    for y in YS:
        c.path([(X0, y), (X1, y)], color="ink", width=style.VECTOR, arrow="->")
    c.circle((0, 0), 1.0, color="ink", width=style.CURVE, fill=tint("ink", 0.85))
    c.label((X1, 1.5), "E_0", pos="right", gap=3)
    c.point((-1.0, 0.0), "P", pos="above left", r=1.8)
    c.point((0.0, 1.0), "Q", pos="above right", r=1.8)

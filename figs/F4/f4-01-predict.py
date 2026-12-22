"""F4, Chapter 1, fig:anf-predict. The question of the chapter opening: where does w = z^2 send a line and a square?

(a) The z plane with the line x = 1 (accent) and a small square of side 0.2 centred on z0 = 1 + 0.5i (shaded).
(b) The w plane, empty but for the image of the point 1, which z^2 leaves in place; the reader predicts the rest.
"""

from _f4_01 import square, xy, zaxes

from phb.figlib import WIDE, figure, style

Z0, S = 1 + 0.5j, 0.2

ALT = ("(a) The z plane, with axes x and y. A vertical line crosses the x axis at 1, and a small shaded square sits "
       "on it at the height 0.5. (b) The w plane, with axes u and v, marked from minus 2 to 2. Only one point is "
       "drawn, at u = 1 on the real axis, and a large question mark stands in the upper left.")


@figure("f4-01-predict", size=(WIDE, 2.0), panels=2, share=False, alt=ALT)
def predict(a, b):
    a.view(-0.5, 1.9, -1.35, 1.35)
    zaxes(a, -0.4, 1.6, -1.2, 1.2, yticks=[-1, 1])
    a.segment((1.0, -1.2), (1.0, 1.2), color="accent", width=style.CURVE)
    a.region(xy(square(Z0, S)), color="accent", k=0.6, edge="ink")
    a.point((1.0, 0.0), "1", pos="below right", r=1.8)
    a.caption = "the z plane"

    b.view(-2.4, 2.6, -2.4, 2.4)
    zaxes(b, -2.2, 2.2, -2.2, 2.2, xticks=[-2, -1, 1, 2], yticks=[-2, -1, 1, 2], names=("u", "v"))
    b.point((1.0, 0.0), r=1.8)
    b.label((-1.0, 1.1), "?", pos="center", size="LARGE")
    b.caption = "the w plane"

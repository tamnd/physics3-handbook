"""M1, Chapter 9, fig:exr-l-two-points (exr:l-two-points). A ball at (3.0, 4.0) m with v = (-2.0, 1.0) m/s, the
origin O and the point A = (1.0, 1.0) m; the dashed line is the line of motion."""

from phb.figlib import WIDE, figure, style

from _m1_06 import Frame

ALT = ("A grid in the x y plane from 0 to 5 metres. A ball at the point 3, 4 has a velocity arrow v that points up "
       "and to the left, with components minus 2 and 1. The line of motion is dashed. The origin O and the point A "
       "at 1, 1 are marked.")


@figure("m1-09-exr-l-two-points", size=(WIDE, 2.5), alt=ALT)
def points(c):
    f = Frame(c, (0, 5.2), (0, 5.2), (0, 0, 3.6, 3.6))
    f.axes(xlabel=r"x\ (\mathrm{m})", ylabel=r"y\ (\mathrm{m})", xticks=[0, 1, 2, 3, 4, 5],
           yticks=[0, 1, 2, 3, 4, 5])
    c.path([f(5.0, 3.0), f(0.0, 5.5)], color="muted", width=style.CONSTR, dash="dashed")
    c.arrow(f(3, 4), f(2.0, 4.5), color="accent", width=style.CURVE, label=r"\mathbf{v}", pos="above")
    c.point(f(3, 4), "m", pos="below right", r=2.8)
    c.point(f(0, 0), "O", pos="above right")
    c.point(f(1, 1), "A", pos="below right")

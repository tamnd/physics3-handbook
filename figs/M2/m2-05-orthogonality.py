"""M2, Chapter 5, fig:chn-orthogonality. Chain of five masses: (a) mode 1, u_{1j} = sin(j pi/6); (b) mode 2,
u_{2j} = sin(j pi/3); (c) the products u_{1j}u_{2j} = 0.433, 0.75, 0, -0.75, -0.433, which add up to 0; (d) the
products u_{1j}u_{1j} = 0.25, 0.75, 1, 0.75, 0.25, which add up to (N + 1)/2 = 3."""

from _m2_05 import S1, S2, S3, bars, shape
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Four bar charts of five bars each. a, mode 1: five bars up, 0.5, 0.87, 1, 0.87, 0.5. b, mode 2: two bars "
       "up of 0.87, a zero bar in the middle, two bars down of 0.87. c, the products of a and b: 0.43 and 0.75 up, "
       "zero, 0.75 and 0.43 down; the sum is 0. d, the squares of mode 1: 0.25, 0.75, 1, 0.75, 0.25, all up; the "
       "sum is 3.")

N = 5


@figure("m2-05-orthogonality", size=(FULL, 2.7), panels=4, cols=2, alt=ALT)
def orthogonality(a, b, c, d):
    u1, u2 = shape(1, N), shape(2, N)
    data = ((a, u1, S1, "mode 1", None), (b, u2, S2, "mode 2", None),
            (c, u1 * u2, S3, "$u_{1j}u_{2j}$", r"\textstyle\sum = 0"),
            (d, u1 * u1, S3, "$u_{1j}u_{1j}$", r"\textstyle\sum = 3"))
    for cv, ys, col, cap, tot in data:
        cv.view(0.2, 7.9, -1.15, 1.15)
        f = ph.Frame(cv, (0, 8), (-1.1, 1.1), box=(0, -1.1, 8, 1.1))
        cv.path([f(0.3, 0), f(5.7, 0)], color="ink", width=style.AXIS)
        bars(cv, f, range(1, N + 1), ys, w=0.55, color=col)
        if tot:
            cv.label(f(6.0, 0.35), tot, pos="right")
        cv.caption = cap

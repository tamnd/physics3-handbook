"""M1, Chapter 6, fig:spring-u. The potential energy U_s = k x^2 / 2 of a spring, with the force F_x = -k x at three
points drawn on the x axis below the curve. k = 1 in the units of the drawing."""

from _m1_06 import Frame, force

from phb.figlib import WIDE, figure, style

ALT = ("A parabola U equals one half k x squared, with its bottom at x equal to 0. Below the axis, force arrows at three "
       "points: a long arrow to the left at a large positive x, a short arrow to the right at a small negative x, and "
       "a long arrow to the right at a large negative x. Each points toward x equal to 0.")


@figure("m1-06-spring-u", size=(WIDE, 2.3), alt=ALT)
def spring_u(c):
    f = Frame(c, (-2.2, 2.2), (-0.9, 2.6), (0, 0, 6.6, 3.6))
    f.axes(xlabel="x", ylabel=r"U_s", xticks=(), yticks=(), grid=False, xat=0.0, yat=0.0)
    c.curve(f.fn(lambda x: 0.5 * x * x, -2.2, 2.2))
    c.label(f(1.9, 0.5 * 1.9 ** 2), r"U_s = \tfrac12 kx^2", pos="right", color="accent")
    for x in (1.8, -0.7, -1.6):
        c.helper(f(x, 0), f(x, 0.5 * x * x))
        c.point(f(x, 0.5 * x * x))
        p = f(x, -0.35)
        force(c, p, (-x * 0.75 * f.kx * 0.6, 0), None)
        c.point(p, r=1.3)
    c.label(f(1.8, -0.35), r"F_x = -kx", pos="below", size="footnotesize", gap=5)

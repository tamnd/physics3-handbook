"""M1, Chapter 1, fig:area-under-vt. The displacement of the cart of Example ex:cart as areas under its v-t graph.

v(t) = 0.75 t^2 - 6 t + 9 = 0.75 (t - 2)(t - 6). The integral of v is x(t) = 0.25 t^3 - 3 t^2 + 9 t, so the areas are
x(2) - x(0) = 8 m, x(6) - x(2) = -8 m and x(8) - x(6) = 8 m. Their sum is 8 m and the sum of their sizes is 24 m.
"""

from _m1_01 import Frame, cart_v, cart_x

from phb.figlib import WIDE, figure

AREAS = [cart_x(2) - cart_x(0), cart_x(6) - cart_x(2), cart_x(8) - cart_x(6)]
assert AREAS == [8, -8, 8] and sum(AREAS) == 8 and sum(abs(a) for a in AREAS) == 24

ALT = ("A velocity graph from 0 to 8 seconds: a parabola that starts at 9 metres per second, falls to zero at 2 "
       "seconds, to minus 3 at 4 seconds, rises to zero at 6 seconds and to 9 at 8 seconds. The area above the axis "
       "from 0 to 2 seconds is marked plus 8 metres, the area below the axis from 2 to 6 seconds minus 8 metres, and "
       "the area above the axis from 6 to 8 seconds plus 8 metres.")


@figure("m1-01-area-under-vt", size=(WIDE, 2.5), alt=ALT)
def area(c):
    f = Frame(c, (0, 8.3), (-4, 9.8), (0, 0, 9.0, 4.6))
    f.axes(ylabel="v\\,(\\mathrm{m/s})", xticks=[2, 4, 6, 8], yticks=[-3, 3, 6, 9])
    for (t0, t1), col in (((0, 2), "series1"), ((2, 6), "series2"), ((6, 8), "series1")):
        pts = [f(t0, 0)] + f.fn(cart_v, t0, t1, 80) + [f(t1, 0)]
        c.region(pts, color=col, k=0.8)
    c.curve(f.fn(cart_v, 0, 8), color="series1")
    c.label(f(0.62, 2.0), "+8\\,\\mathrm{m}", pos="center", size="footnotesize")
    c.label(f(4, -1.45), "-8\\,\\mathrm{m}", pos="center", size="footnotesize")
    c.label(f(7.38, 2.0), "+8\\,\\mathrm{m}", pos="center", size="footnotesize")

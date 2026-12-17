"""M1, Chapter 1, fig:cart-three-graphs. Position, velocity and acceleration of the cart of Example ex:cart.

x(t) = 0.25 t^3 - 3 t^2 + 9 t, v(t) = 0.75 t^2 - 6 t + 9, a(t) = 1.5 t - 6 (SI units), 0 <= t <= 8 s. Where a < 0
(t < 4 s) the x-t graph bends down; where a > 0 it bends up. The dashed line at t = 4 s marks a = 0, the steepest
descent of x.
"""

from _m1_01 import Frame, cart_a, cart_v, cart_x

from phb.figlib import WIDE, figure, style

ALT = ("Three graphs on one time axis from 0 to 8 seconds. Position: up to 8 metres, down to 0, up to 8. Velocity: "
       "a parabola from 9 down to minus 3 at 4 seconds and back to 9. Acceleration: a straight line from minus 6 "
       "through zero at 4 seconds to 6. A dashed vertical line at 4 seconds crosses all three.")


@figure("m1-01-cart-three-graphs", size=(WIDE, 3.6), alt=ALT)
def cart(c):
    rows = ((cart_x, (0, 9), "x\\,(\\mathrm{m})", [4, 8], 7.0, 2.6),
            (cart_v, (-4, 9.5), "v\\,(\\mathrm{m/s})", [-3, 3, 6, 9], 3.3, 2.9),
            (cart_a, (-6.5, 6.5), "a\\,(\\mathrm{m/s^2})", [-6, -3, 3, 6], 0, 2.6))
    for fun, yr, lab, yt, y0, h in rows:
        f = Frame(c, (0, 8.3), yr, (0, y0, 8.5, y0 + h))
        f.axes(ylabel=lab, xticks=[2, 4, 6, 8], yticks=yt)
        c.curve(f.fn(fun, 0, 8), color="accent")
        c.helper(f(4, yr[0]), f(4, yr[1]))

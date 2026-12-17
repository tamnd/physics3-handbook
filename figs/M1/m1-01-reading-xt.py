"""M1, Chapter 1, fig:reading-xt. Reading the velocity off an x-t graph: the slope of the tangent at five instants.

The cart of Section 1.2, x(t) = 0.25 t^3 - 3 t^2 + 9 t (m, s). Short tangent lines at t = 1, 2, 4, 6 and 7.5 s have
the slopes v = 3.75, 0, -3, 0 and 6.19 m/s.
"""

from _m1_01 import Frame, cart_v, cart_x

from phb.figlib import WIDE, figure, style

PTS = [(1.0, "A"), (2.0, "B"), (4.0, "C"), (6.0, "D"), (7.5, "E")]
assert [round(cart_v(t), 2) for t, _ in PTS] == [3.75, 0, -3, 0, 6.19]

ALT = ("A smooth curve of position against time from 0 to 8 seconds. It rises to 8 metres at 2 seconds, falls to 0 "
       "at 6 seconds and rises to 8 metres again at 8 seconds. Five points A to E carry short coloured tangent "
       "lines: rising at A, flat at B, falling at C, flat at D and rising at E.")


@figure("m1-01-reading-xt", size=(WIDE, 2.5), alt=ALT)
def reading(c):
    f = Frame(c, (0, 8.3), (0, 9.5), (0, 0, 9.0, 4.8))
    f.axes(ylabel="x\\,(\\mathrm{m})", xticks=range(1, 9), yticks=[2, 4, 6, 8])
    c.curve(f.fn(cart_x, 0, 8), color="ink")
    for t, name in PTS:
        s, x = cart_v(t), cart_x(t)
        h = 0.6 / (1 + abs(s) / 2)
        c.segment(f(t - h, x - h * s), f(t + h, x + h * s), color="accent", width=style.CURVE)
        c.point(f(t, x), label=name, pos="above" if name in "B" else ("above" if name == "D" else "left" if name == "E" else "right"))

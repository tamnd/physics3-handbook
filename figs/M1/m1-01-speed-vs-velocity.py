"""M1, Chapter 1, fig:speed-vs-velocity. The velocity of the cart changes sign; its speed never does.

The cart of Section 1.2: v(t) = 0.75 t^2 - 6 t + 9 = 0.75 (t - 2)(t - 6) m/s. Panel (a) is v(t), negative between 2
and 6 s; panel (b) is the speed |v(t)|.
"""

from _m1_01 import Frame, cart_v

from phb.figlib import FULL, figure, style

assert cart_v(0) == 9 and cart_v(4) == -3 and cart_v(8) == 9

ALT = ("Two graphs against time from 0 to 8 seconds. Left: the velocity starts at 9 metres per second, goes down "
       "through zero at 2 seconds to minus 3 at 4 seconds, and back up through zero at 6 seconds to 9. Right: the "
       "speed is the same curve with the part below zero turned up, so it touches zero at 2 and 6 seconds.")


@figure("m1-01-speed-vs-velocity", size=(FULL, 2.0), alt=ALT)
def speed(c):
    a = Frame(c, (0, 8.3), (-4, 9.5), (0, 0, 5.6, 4.2))
    a.axes(ylabel="v\\,(\\mathrm{m/s})", xticks=[2, 4, 6, 8], yticks=[-3, 3, 6, 9])
    c.curve(a.fn(cart_v, 0, 8), color="accent")
    b = Frame(c, (0, 8.3), (-4, 9.5), (7.6, 0, 13.2, 4.2))
    b.axes(ylabel="|v|\\,(\\mathrm{m/s})", xticks=[2, 4, 6, 8], yticks=[-3, 3, 6, 9], yticklabels=["", "3", "6", "9"])
    c.curve(b.fn(lambda t: abs(cart_v(t)), 0, 8), color="accent")
    c.path(b.fn(cart_v, 2, 6), color="muted", width=style.CONSTR, dash="dashed")

"""S14, Chapter 3, fig:acc-strips. The area under a changing velocity, cut into thin strips.

The curve is the made-up car of _s14_03a.soft_v. Each strip is 1 s wide and as high as the velocity at its middle, so
its area is the displacement in that second, to a good approximation. One strip, from 7 s to 8 s, is darker and is
marked v Δt. Thinner strips fit the curve better; their total tends to the area under the curve.
"""

from _s14_03a import soft_v

from phb.figlib import figure, style
from phb.figlib import physics as ph

T = 12
DARK = 7

ALT = ("A graph of velocity v from 0 to 25 m/s against time t from 0 to 12 s, with a curve that rises steeply at "
       "first and then less steeply. Under the curve are twelve thin shaded strips, each 1 s wide, whose tops are "
       "close to the curve. The strip from 7 s to 8 s is darker and is marked v Δt.")


@figure("s14-03-strips", size=(4.6, 2.1), aspect="auto", alt=ALT)
def strips(c):
    f = ph.Frame(c, (0, 13), (0, 25))
    f.axes("t", "v", "s", "m/s", xticks=range(0, 13, 2), yticks=range(0, 26, 5), over=(0.4, 2.0))
    for k in range(T):
        v = soft_v(k + 0.5)
        c.region([f(k, 0), f(k + 1, 0), f(k + 1, v), f(k, v)], k=0.55 if k == DARK else 0.82, edge="accent",
                 width=style.AXIS)
    f.curve(soft_v, 0, T)
    c.label(f(DARK + 0.5, soft_v(DARK + 0.5) / 2), r"v\,\Delta t", pos="center")

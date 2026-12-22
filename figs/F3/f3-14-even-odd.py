"""F3, Chapter 14, fig:fsr-even-odd. An even and an odd signal.

(a) The triangle wave is even, s(-t) = s(t): its graph is its own mirror image in the vertical axis, and it has only
cosines. (b) The square wave is odd, s(-t) = -s(t): turned by half a turn about the origin, the graph is the same,
and it has only sines. The marked pairs of points at t = +-0.3 T show the rule (asserted).
"""

import numpy as np
from _f3_14 import square, triangle

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = np.linspace(-1, 1, 2001)  # the curves stop at |t| = T; the frame has a margin
T0 = 0.3
assert abs(triangle(-T0) - triangle(T0)) < 1e-12 and abs(square(-T0) + square(T0)) < 1e-12

ALT = ("Two graphs over two periods centred on t = 0. (a) A triangle wave with a peak at t = 0; two dots at the "
       "same height at t = minus 0.3 T and plus 0.3 T, joined by a dashed horizontal line. (b) A square wave "
       "that is plus 1 right after t = 0 and minus 1 right before; two dots at plus 1 and minus 1, at t = plus and "
       "minus 0.3 T, joined by a dashed line through the origin.")


def panel(c, f_wave, cap, odd):
    f = ph.Frame(c, (-1.1, 1.1), (-1.4, 1.4), box=(0, 0, 2.3, 1.6))
    f.axes("", "", xticks=(-1, -0.5, 0, 0.5, 1), yticks=(-1, 0, 1), xat=-1.4, yat=-1.1)
    c.label(f(-1.1, 1.4) + (0, 0.2), r"s/A", pos="right", gap=2)
    c.label(f(1.1, -1.4) + (0.2, 0), r"t/T", pos="right", gap=2)
    if odd:
        for k in range(-2, 2):
            y = 1.0 if k % 2 == 0 else -1.0
            c.path([f(k / 2, y), f((k + 1) / 2, y)], color="accent", width=style.CURVE)
            c.path([f(k / 2, -1), f(k / 2, 1)], color="accent", width=style.CTRL)
    else:
        f.curve((T, f_wave(T)), color="accent", width=style.CURVE)
    p, q = f(-T0, float(f_wave(-T0))), f(T0, float(f_wave(T0)))
    c.path([p, q], color="ink", width=style.CTRL, dash="dashed")
    c.point(p, color="ink", r=1.8)
    c.point(q, color="ink", r=1.8)
    c.caption = cap


@figure("f3-14-even-odd", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def even_odd(a, b):
    panel(a, triangle, r"even: $s(-t) = s(t)$", False)
    panel(b, square, r"odd: $s(-t) = -s(t)$", True)

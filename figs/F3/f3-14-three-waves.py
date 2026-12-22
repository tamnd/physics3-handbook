"""F3, Chapter 14, fig:fsr-three-waves. The square, the triangle and the sawtooth with their partial sums.

Each wave (grey), its partial sum S_1 (dashed) and S_9 (accent) over 1.5 periods. The triangle is close after the
first term (largest error 0.19 A for N = 1 and 0.040 A for N = 9, at the corners); the square and the sawtooth keep a
wiggle at each jump (asserted).
"""

import numpy as np
from _f3_14 import WAVES, partial

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = np.linspace(-0.5, 1.0, 1501)
_t = np.linspace(-0.5, 0.5, 100001)
assert abs(np.abs(partial("triangle", 1, _t) - WAVES["triangle"](_t)).max() - 0.1894) < 1e-4
assert abs(np.abs(partial("triangle", 9, _t) - WAVES["triangle"](_t)).max() - 0.0404) < 1e-4

ALT = ("Three graphs, each over one and a half periods. In each, the wave in grey, the first harmonic alone as a "
       "dashed curve, and the sum up to the ninth harmonic in the accent colour. (a) The square wave: the sum is "
       "flat with ripples, and overshoots at each jump. (b) The triangle wave: the sum lies on the triangle "
       "except for slightly rounded corners. (c) The sawtooth, which rises along a straight line and drops back at "
       "each jump: the sum follows the ramp with ripples, and overshoots at the jumps.")


def panel(c, name, cap):
    f = ph.Frame(c, (-0.5, 1.0), (-1.35, 1.35), box=(0, 0, 1.45, 1.5))
    f.axes("", "", xticks=(-0.5, 0, 0.5, 1), yticks=(-1, 0, 1), xat=-1.35, yat=-0.5,
           xticklabels=("", "0", "0.5", "1"))
    c.path([f(-0.5, 0), f(1, 0)], color="light", width=style.GRID)
    c.label(f(1.0, -1.35) + (0.2, 0), r"t/T", pos="right", gap=2)
    w = WAVES[name](T)
    jumps = np.where(np.abs(np.diff(w)) > 0.5)[0]
    start = 0
    for j in list(jumps) + [len(T) - 1]:
        f.curve((T[start:j + 1], w[start:j + 1]), color="muted", width=style.CURVE)
        start = j + 1
    f.curve((T, partial(name, 1, T)), color="ink", width=style.CTRL, dash="dashed")
    f.curve((T, partial(name, 9, T)), color="accent", width=style.VECTOR)
    c.caption = cap


@figure("f3-14-three-waves", size=(FULL, 2.1), panels=3, share=False, alt=ALT)
def three_waves(a, b, c):
    panel(a, "square", "the square wave")
    panel(b, "triangle", "the triangle")
    panel(c, "sawtooth", "the sawtooth")

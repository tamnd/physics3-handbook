"""Q2, Chapter 2, fig:sst-clock. The lowest state of a box at t = 0, h/(8E) and h/(4E): the value of Psi at nine places
as an arrow in the complex plane with the real axis up, so the arrows turn clockwise (eq:sst-clock).
"""

import math
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import box  # noqa: E402

ALT = ("Three panels with the walls of a box and nine arrows that start on the axis x between them. A dashed curve, "
       "half a wave, gives the lengths of the arrows and is the same in the three panels. In the first panel all "
       "the arrows point up and touch the curve. In the second all of them have turned by 45 degrees to the right. "
       "In the third they all lie along the axis and point to the right.")
WORDS = [r"$t = 0$", r"$t = h/8E$", r"$t = h/4E$"]


@figure("q2-02-clock", size=(FULL, 1.9), panels=3, share=True, alt=ALT)
def clock(*panels):
    for k, c in enumerate(panels):
        turn = k * math.pi / 4
        g = ph.Frame(c, (0, 1), (0, 1.5), box=(0, 0, 4.2, 2.4))
        g.axes("x", "", "", "", xticks=[], yticks=[], over=(0.12, 0.0))
        c.segment(g(1, 0), g(1, 1.5), color="ink", width=style.AXIS)
        g.curve(lambda x: box(1, x), n=121, color="muted", dash="dashed", width=style.VECTOR)
        for i in range(1, 10):
            x, y = g(i / 10, 0)
            r = 1.6 * box(1, i / 10)
            c.arrow((x, y), (x + r * math.sin(turn), y + r * math.cos(turn)), color="accent", width=style.VECTOR)
        c.label(g(0, 0), "0", pos="below", size="footnotesize")
        c.label(g(1, 0), "a", pos="below", size="footnotesize")
        c.caption = WORDS[k]

"""Q2, Chapter 2, fig:sst-clock. The lowest state of a box at t = 0, h/(8E) and h/(4E): the value of Psi at five places
as an arrow in the complex plane with the real axis up, so the arrows turn clockwise (eq:sst-clock).
"""

import math
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import box  # noqa: E402

ALT = ("Three panels with the walls of a box and five arrows that start on the axis x between them. A dashed curve, "
       "half a wave, gives the lengths of the arrows and is the same in the three panels. In the first panel all the "
       "arrows point up and touch the curve. In the second all of them have turned by 45 degrees to the right. In "
       "the third they lie along the axis, one behind the other, and point to the right.")
SCALE = 0.33                        # the longest arrow is shorter than the way to the next one
WORDS = [r"$t = 0$", r"$t = h/8E$", r"$t = h/4E$"]


@figure("q2-02-clock", size=(FULL, 1.4), panels=3, share=True, alt=ALT)
def clock(*panels):
    for k, c in enumerate(panels):
        turn = k * math.pi / 4
        g = ph.Frame(c, (0, 1), (0, 1), box=(0, 0, 4.2, 1.3))
        g.axes("x", "", "", "", xticks=[], yticks=[], over=(0.12, 0.0))
        c.segment(g(1, 0), g(1, 1), color="ink", width=style.AXIS)
        g.curve(lambda x: SCALE * box(1, x), n=121, color="muted", dash="dashed", width=style.VECTOR)
        for i in range(1, 6):
            x, y = g(i / 6, 0)
            r = 1.3 * SCALE * box(1, i / 6)
            c.point((x, y), color="accent", r=1.2)
            c.arrow((x, y), (x + r * math.sin(turn), y + r * math.cos(turn)), color="accent", width=style.VECTOR)
        c.label(g(0, 0), "0", pos="below", size="footnotesize")
        c.label(g(1, 0), "a", pos="below", size="footnotesize")
        c.caption = WORDS[k]

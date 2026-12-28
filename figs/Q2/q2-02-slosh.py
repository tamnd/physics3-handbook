"""Q2, Chapter 2, fig:sst-slosh. The density of (psi_1 + psi_2)/sqrt(2) in a box at 0, T/6, T/3 and T/2, half a period
(eq:sst-beat).
"""

import math
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import box  # noqa: E402

ALT = ("Four panels, each a density over a box from 0 to a. At t = 0 there is one high hump on the left and nearly "
       "nothing on the right. After a sixth of the period the hump is lower, and a part has moved to the right. "
       "After a third the larger part is on the right. After half a period the density is the mirror image of the "
       "first panel, a high hump on the right.")
WORDS = [r"$t = 0$", r"$t = T/6$", r"$t = T/3$", r"$t = T/2$"]


@figure("q2-02-slosh", size=(FULL, 1.7), panels=4, share=True, alt=ALT)
def slosh(*panels):
    for k, c in enumerate(panels):
        s = math.cos(k * math.pi / 3)
        g = ph.Frame(c, (0, 1), (0, 3.4), box=(0, 0, 2.9, 2.5))
        ys = [(box(1, i / 160) ** 2 + box(2, i / 160) ** 2) / 2 + box(1, i / 160) * box(2, i / 160) * s
              for i in range(161)]
        c.region([g(0, 0)] + [g(i / 160, y) for i, y in enumerate(ys)] + [g(1, 0)], color="accent", k=0.75)
        g.axes("x", r"|\Psi|^2" if k == 0 else "", "", "", xticks=[], yticks=[], over=(0.13, 0.05))
        c.segment(g(1, 0), g(1, 3.4), color="ink", width=style.AXIS)
        g.curve(([i / 160 for i in range(161)], ys), color="accent")
        c.label(g(0, 0), "0", pos="below", size="footnotesize")
        c.label(g(1, 0), "a", pos="below", size="footnotesize")
        c.caption = WORDS[k]

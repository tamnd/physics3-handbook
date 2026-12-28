"""Q2, Chapter 6, fig:cmt-shift. Read a place and move by 2, in both orders.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_06 import near  # noqa: E402

AT, STEP = 3, 2
assert near(AT + STEP, 5, 9)
ALT = ("Two number lines from 0 to 7. In picture a the reading 3 is taken at the place 3, and then an arrow takes the particle "
       "to 5. In picture b an arrow takes the particle from 3 to 5 first, and then the reading 5 is taken there.")


def line(c, read):
    c.arrow((-0.3, 0), (7.5, 0), color="ink", width=style.AXIS)
    for i in range(8):
        c.tick((i, 0), (0, 1))
        c.label((i, 0), str(i), pos="below", size="footnotesize", gap=3, tick=True)
    c.circle((AT, 0.42), 0.2, color="ink", width=style.VECTOR)
    c.circle((AT + STEP, 0.42), 0.2, color="ink", width=style.VECTOR)
    c.arrow((AT + 0.3, 0.42), (AT + STEP - 0.3, 0.42), color="ink", width=style.VECTOR)
    c.label((AT + 1, 0.42), "d", pos="above", size="footnotesize", gap=3)
    c.region([(read - 0.42, 1.05), (read + 0.42, 1.05), (read + 0.42, 1.75), (read - 0.42, 1.75)], color="accent", k=0.85, edge="accent")
    c.segment((read, 1.05), (read, 0.66), color="accent", width=style.VECTOR)
    c.label((read, 1.4), str(read), pos="center")
    c.view(-0.5, 7.7, -0.6, 1.95)


@figure("q2-06-shift", size=(FULL, 1.5), panels=2, share=True, alt=ALT)
def shift(a, b):
    line(a, AT)
    line(b, AT + STEP)
    a.caption, b.caption = "first read, then move", "first move, then read"

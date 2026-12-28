"""Q2, Chapter 4, fig:qho-lab-setup. Two bottles on cords below a stick, joined by a chain of rubber bands. The
angles are drawn larger than in the lab.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

OUT, TOP, LOW = 0.32, 3.3, 0.0
ALT = ("Two panels. Each shows a stick with two cords that hang from it, and a bottle at the end of each cord. A "
       "zigzag chain joins the middles of the bottles and pulls them a little towards each other. Dashed lines show "
       "where the cords would hang without it. Panel a: a hand, drawn as two small blocks, holds the left bottle. A "
       "double arrow under the right bottle shows its swing. Panel b: both bottles have such arrows.")


def bottle(c, x):
    c.path([(x - 0.24, LOW - 0.5), (x - 0.24, LOW + 0.35), (x - 0.08, LOW + 0.6), (x - 0.08, LOW + 0.75),
            (x + 0.08, LOW + 0.75), (x + 0.08, LOW + 0.6), (x + 0.24, LOW + 0.35), (x + 0.24, LOW - 0.5),
            (x - 0.24, LOW - 0.5)], color="ink", width=style.VECTOR)


def swing(c, x):
    c.arrow((x, -0.75), (x + 0.4, -0.75), color="accent", width=style.VECTOR)
    c.arrow((x, -0.75), (x - 0.4, -0.75), color="accent", width=style.VECTOR)


@figure("q2-04-lab-setup", size=(FULL, 2.9), panels=2, share=True, alt=ALT)
def lab_setup(a, b):
    for c, held in ((a, True), (b, False)):
        c.region([(0, TOP), (4.2, TOP), (4.2, TOP + 0.16), (0, TOP + 0.16)], color="muted", k=0.5)
        for x, s in ((0.7, 1), (3.5, -1)):
            c.segment((x, TOP), (x, LOW - 0.5), color="muted", width=style.CTRL, dash="dashed")
            c.segment((x, TOP), (x + s * OUT, LOW + 0.75), color="ink", width=style.CTRL)
            bottle(c, x + s * OUT)
            if not (held and s == 1):
                swing(c, x + s * OUT)
        left, right, n = 0.7 + OUT + 0.24, 3.5 - OUT - 0.24, 14
        step = (right - left) / n
        c.path([(left, LOW)] + [(left + (i + 0.5) * step, LOW + (0.1 if i % 2 else -0.1)) for i in range(n)]
               + [(right, LOW)], color="accent", width=style.VECTOR)
        if held:
            for x in (0.7 + OUT - 0.42, 0.7 + OUT + 0.26):
                c.region([(x, -0.42), (x + 0.16, -0.42), (x + 0.16, -0.16), (x, -0.16)], color="ink", k=0.7)
    a.caption, b.caption = "one bottle held", "both free"

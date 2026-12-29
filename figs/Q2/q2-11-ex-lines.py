"""Q2, Chapter 11, fig:ptb-ex-lines. Two lines of hydrogen that end on 1s, from n = 3 and n = 4, with a small blur.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_11 import A_FINE, near  # noqa: E402

GHZ = 4.135667696  # ueV per GHz
GAPS = [A_FINE / (2 * n ** 3) / GHZ for n in (3, 4)]
assert near(GAPS[0], 3.24, 6e-3) and near(GAPS[1], 1.37, 6e-3), GAPS
ALT = ("Two plots of light against the frequency from minus 5 to 2 gigahertz, each with a high peak at zero and one half as high to its left. In "
       "picture a the lower peak is at minus 3.2, in picture b at minus 1.4.")


@figure("q2-11-ex-lines", size=(0.95 * FULL, 2.2), panels=2, share=True, alt=ALT)
def lines(a, b):
    for p, gap in ((a, GAPS[0]), (b, GAPS[1])):
        g = ph.Frame(p, (-5, 2), (0, 1.1), box=(0, 0, 4.2, 2.6))
        g.axes("f", "", "GHz", "", xticks=range(-5, 3), yticks=(), over=(0.15, 0.15))
        g.curve(lambda x: math.exp(-0.5 * (x / 0.2) ** 2) + 0.5 * math.exp(-0.5 * ((x + gap) / 0.2) ** 2), n=350)  # noqa: B023
        p.text(g(-4.7, 1.12), "light", pos="right", gap=6)
        p.caption = ""

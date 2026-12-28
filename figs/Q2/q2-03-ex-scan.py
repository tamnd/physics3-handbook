"""Q2, Chapter 3, fig:tnl-ex-scan. A scan at constant height over atoms that are 0.288 nm apart, with 0.030 nm between
hill and valley, and an edge of one layer (0.235 nm) in the middle. The work function is 4.5 eV.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03b import ONE  # noqa: E402

K2 = 2 * ONE * math.sqrt(4.5)
assert f"{K2:.1f} {math.exp(K2 * 0.030):.1f} {math.exp(K2 * 0.235):.0f}" == "21.7 1.9 165"


def current(x):
    layer = 0.235 / (1 + math.exp(-(x - 2.016) / 0.02))
    return math.log10(0.02) + (K2 * (layer + 0.030 * (1 + math.cos(2 * math.pi * x / 0.288)) / 2)) / math.log(10)


assert f"{10 ** current(0.288 * 3):.3f} {10 ** current(0.288 * 10):.1f}" == "0.038 6.3"
ALT = ("The current on a logarithmic scale from 0.01 to 10 nanoamperes against the way of the tip from 0 to 4 "
       "nanometres. On the left the curve goes up and down in equal ripples between 0.020 and 0.038, seven ripples "
       "in 2 nanometres. At 2.0 it climbs steeply. On the right the same ripples go on between 3.3 and 6.3.")


@figure("q2-03-ex-scan", size=(FULL, 2.7), alt=ALT)
def ex_scan(c):
    g = ph.Frame(c, (0, 4), (-2, 1), box=(0, 0, 9.4, 4.6))
    for d in (-2, -1, 0):
        for m in range(2, 11):
            c.segment(g(0, d + math.log10(m)), g(4, d + math.log10(m)), color="muted!50", width=style.AXIS)
    for i in range(1, 9):
        c.segment(g(i / 2, -2), g(i / 2, 1), color="muted!50", width=style.AXIS)
    g.axes("x", "I", "nm", "nA", xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4], yticks=[-2, -1, 0, 1],
           yticklabels=["0.01", "0.1", "1", "10"], over=(0.12, 0.12))
    g.curve(current, n=900, color="accent")

"""Q2, Chapter 5, fig:brk-ammonia. The two levels of ammonia against the field, and the chance for the favourable side in the lower one.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import near  # noqa: E402

HALF, DIP = 0.04936, 4.92e-30 * 1e6 / 1.602176634e-19 * 1e3  # meV, and meV for each MV/m
assert near(HALF / DIP, 1.61, 2) and near((math.hypot(HALF, 0.3 * DIP) - HALF) * 1e3, 0.85, 2)
ALT = ("Picture a: two curves against the field from 0 to 4 megavolts per metre. They start level at plus and minus 0.05 "
       "millielectronvolts and bend up and down towards two dashed straight lines that start together at zero. Picture b: "
       "one curve that starts at one half, rises steeply and comes close to 1 at the right.")


@figure("q2-05-ammonia", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def ammonia(a, b):
    f = ph.Frame(a, (0, 4), (-0.15, 0.15), box=(0, 0, 4.2, 3.0))
    f.axes(r"\mathcal{E}", "E - E_0", "MV/m", "meV", xticks=[0, 1, 2, 3, 4], yticks=[-0.1, 0, 0.1], over=(0.12, 0.1))
    a.segment(f(0, 0), f(4, 0), color="light", width=style.AXIS)
    for s in (1, -1):
        f.curve(lambda x, s=s: s * DIP * x, n=2, color="muted", dash="dashed")
        f.curve(lambda x, s=s: s * math.hypot(HALF, DIP * x), n=80, color="accent" if s < 0 else "ink")
    g = ph.Frame(b, (0, 4), (0, 1.05), box=(0, 0, 4.2, 3.0))
    g.axes(r"\mathcal{E}", "P", "MV/m", "", xticks=[0, 1, 2, 3, 4], yticks=[0, 0.5, 1], over=(0.12, 0.1))
    b.segment(g(0, 1), g(4, 1), color="light", width=style.AXIS)
    g.curve(lambda x: 0.5 * (1 + DIP * x / math.hypot(HALF, DIP * x)), n=80, color="accent")
    a.caption, b.caption = "the levels", "the favourable side"

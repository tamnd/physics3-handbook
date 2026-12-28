"""Q2, Chapter 2, fig:sst-mean. The mean position a/2 - (16a/9 pi^2) cos(2 pi t/T) in a box of 1 nm with T = 3.67 fs
(ex:sst-slosh, asserted).
"""

import math
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import E1, HPL  # noqa: E402

T, SWING = HPL / (3 * E1), 16 / (9 * math.pi ** 2)
assert (f"{T:.2f}", f"{SWING:.2f}", f"{2 * math.pi / T * SWING:.2f}") == ("3.67", "0.18", "0.31")       # fs, nm, nm/fs
ALT = ("The mean position against the time from 0 to 7.3 femtoseconds. It starts at 0.32 nanometres, rises to 0.68 "
       "after 1.8 femtoseconds and swings to and fro twice, a cosine around the dashed line at 0.5. The axis goes "
       "from 0 to 1 nanometre, the two walls.")


@figure("q2-02-mean", size=(WIDE, 1.9), alt=ALT)
def mean(c):
    g = ph.Frame(c, (0, 7.6), (0, 1), box=(0, 0, 8.4, 3.0))
    g.axes("t", r"\langle x \rangle", "fs", "nm", xticks=[0, 1, 2, 3, 4, 5, 6, 7], yticks=[0, 0.5, 1], over=(0.05, 0.1))
    c.segment(g(0, 0.5), g(7.6, 0.5), color="ink", dash="dashed", width=style.CTRL)
    g.curve(lambda t: 0.5 - SWING * math.cos(2 * math.pi * t / T), x0=0, x1=2 * T, n=241, color="accent")
    ph.dimension(c, g(0, 0.1), g(T, 0.1), "T", offset=0)

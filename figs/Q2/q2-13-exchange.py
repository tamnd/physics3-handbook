"""Q2, Chapter 13, fig:tdp-exchange. The probability of state 2 for a steady coupling, for three distances of the levels.
"""

import math
import os
import sys

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_13 import near, rabi  # noqa: E402

assert near(rabi(1, 3, math.pi / math.sqrt(10)), 0.1, 9)
ALT = ("Picture a: the probability of state 2 against the time, in units of pi divided by the coupling, from 0 to 4. The black curve for equal levels "
       "swings between 0 and 1 and has its tops at 1 and 3. The dashed curve for a distance as large as the coupling swings up to one half, "
       "faster. The red curve for three times the coupling swings up to one tenth, faster still. Picture b: the largest probability "
       "against the distance of the levels from minus 6 to 6 times the coupling. It is a peak with the height 1 at zero, one half at plus and minus 1 "
       "and one tenth at plus and minus 3.")


@figure("q2-13-exchange", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def exchange(a, b):
    f = ph.Frame(a, (0, 4), (0, 1.1), box=(0, 0, 4.4, 3.2))
    f.axes(r"\Omega t/\pi", "P_2", "", "", xticks=range(5), yticks=(0, 0.5, 1), over=(0.2, 0.15))
    for d, col, dash in ((0, "ink", "solid"), (1, "ink", "dashed"), (3, "accent", "solid")):
        f.curve(lambda x, d=d: rabi(1, d, math.pi * x), color=col, dash=dash, n=160)
    a.label(f(1.0, 1.0), "0", pos="above", gap=3)
    a.label(f(2.1, 0.5), r"\Omega", pos="above", gap=3)
    a.label(f(2.84, 0.1), r"3\,\Omega", pos="above", color="accent", gap=3)
    g = ph.Frame(b, (-6, 6), (0, 1.1), box=(0, 0, 4.4, 3.2))
    g.axes(r"\omega_0/\Omega", "", "", "", xticks=(-6, -3, 0, 3, 6), yticks=(0, 0.5, 1), over=(0.2, 0.15))
    g.curve(lambda x: 1 / (1 + x * x), n=160, color="ink")
    for x, col in ((0, "ink"), (1, "ink"), (3, "accent")):
        g.point(x, 1 / (1 + x * x), color=col, r=2.4)
    a.caption, b.caption = "against the time", "the largest probability"

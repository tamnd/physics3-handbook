"""Q2, Chapter 13, fig:tdp-peaks. The peak against the detuning, for longer pushes and for a stronger one.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_13 import near, rabi, width  # noqa: E402

assert all(near(width(math.pi / t, t) * t / (2 * math.pi), 0.80, 2) for t in (1, 2, 4))
assert near(rabi(3 * math.pi, 0, 1), 1, 9)
ALT = ("Two graphs of the probability of state 2 against the detuning in hertz times the length of the push. Picture a: three peaks with the height 1 in the "
       "middle. The dashed one belongs to the shortest push and is the widest, the black one is half as wide, and the red one for the "
       "longest push is half as wide again. Picture b: the black peak of a push that turns the state over once, and a red pattern of a push that is three times "
       "as strong. It has the height 1 in the middle, dips to zero at 1.3, and has high side peaks out to 3.")


@figure("q2-13-peaks", size=(FULL, 2.7), panels=2, share=False, alt=ALT)
def peaks(a, b):
    f = ph.Frame(a, (-1.6, 1.6), (0, 1.1), box=(0, 0, 4.4, 3.2))
    f.axes(r"\Delta f\,t_1", "P_2", "", "", xticks=(-1, 0, 1), yticks=(0, 0.5, 1), over=(0.2, 0.15))
    for t, col, dash in ((1, "ink", "dashed"), (2, "ink", "solid"), (4, "accent", "solid")):
        f.curve(lambda x, t=t: rabi(math.pi / t, 2 * math.pi * x, t), color=col, dash=dash, n=240)
    for y, name, col, dash in ((0.92, "t_1", "ink", "dashed"), (0.76, "2t_1", "ink", "solid"), (0.6, "4t_1", "accent", "solid")):
        a.segment(f(1.06, y), f(1.32, y), color=col, dash=dash, width=style.CURVE)
        a.label(f(1.32, y), name, pos="right", color=col, gap=3)
    g = ph.Frame(b, (-3.2, 3.2), (0, 1.1), box=(0, 0, 4.4, 3.2))
    g.axes(r"\Delta f\,t", "", "", "", xticks=(-3, -2, -1, 0, 1, 2, 3), yticks=(0, 0.5, 1), over=(0.2, 0.15))
    g.curve(lambda x: rabi(3 * math.pi, 2 * math.pi * x, 1), color="accent", n=300)
    g.curve(lambda x: rabi(math.pi, 2 * math.pi * x, 1), color="ink", n=240)
    a.caption, b.caption = "three pushes that turn over once", "a push three times as strong"

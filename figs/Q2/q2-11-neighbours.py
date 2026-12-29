"""Q2, Chapter 11, fig:ptb-neighbours. The lowest state of a box of 1 nm with a bump of 3 eV: old state plus a part of the third one, and the exact state.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_11 import E1, HB, levels, near, state  # noqa: E402

FLOOR = [(0.45, 0.0), (0.1, 3.0), (0.45, 0.0)]


def psi(n, x):
    return math.sqrt(2) * math.sin(n * math.pi * x)


LINK = sum(psi(1, x) * psi(3, x) for x in (0.45 + 0.1 * (i + 0.5) / 400 for i in range(400))) * 0.1 / 400 * 3.0
PART = LINK / (E1 - 9 * E1)
assert near(PART, 0.19, 5e-3) and HB > 0, PART
EXACT = state(FLOOR, levels(FLOOR, 1)[0])
ALT = ("Two plots over a box from 0 to 1 nanometre, with a grey strip in the middle for the bump. Picture a: a black arch with the height 1.4, "
       "and a low red wave with three half waves, which is negative in the middle. Picture b: a red and a black curve with a "
       "dent in the middle, both about 1.2 there and 1.3 at the sides. The black one lies a little lower in the middle.")


@figure("q2-11-neighbours", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def neighbours(a, b):
    for p in (a, b):
        g = ph.Frame(p, (0, 1), (-0.4, 1.6), box=(0, 0, 4.4, 3.0))
        p.region([g(0.45, -0.4), g(0.55, -0.4), g(0.55, 1.6), g(0.45, 1.6)], color="ink", k=0.9)
        g.axes("x", r"\psi" if p is a else "", "nm", "", xticks=(0, 0.5, 1), yticks=(0, 0.5, 1, 1.5), over=(0.2, 0.15), grid=False)
        p.segment(g(0, 0), g(1, 0), color="muted", width=style.AXIS)
        if p is a:
            p.path(g.fn(lambda x: psi(1, x)), color="ink", width=style.CURVE)
            p.curve(g.fn(lambda x: PART * psi(3, x)))
            p.label(g(0.2, 1.1), r"\psi_1", pos="left", gap=5)
            p.label(g(0.74, 0.45), r"0.19\,\psi_3", pos="center", color="accent")
        else:
            p.path([g(i / 400, u) for i, u in enumerate(EXACT)], color="ink", width=style.CURVE)
            p.curve(g.fn(lambda x: psi(1, x) + PART * psi(3, x)))
            p.text(g(0.05, 1.3), "sum", pos="right", color="accent", gap=2)
            p.text(g(0.6, 0.85), "exact", pos="right", gap=4)
            p.segment(g(0.62, 0.92), g(0.535, EXACT[214] - 0.03), color="muted", width=style.CTRL)
    a.caption, b.caption = "the parts", "the state with the bump"

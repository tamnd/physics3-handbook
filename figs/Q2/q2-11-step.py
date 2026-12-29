"""Q2, Chapter 11, fig:ptb-step. A box of 1 nm with a step of 1 eV: the levels, and the density of the lowest state.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_11 import E1, STEP, levels, near, state  # noqa: E402

FLOOR = [(0.5, 0.0), (0.5, 1.0)]
NEW = levels(FLOOR, 3)
RHO = [u * u for u in state(FLOOR, NEW[0])]
OLD = [E1 * n * n for n in (1, 2, 3)]
assert near(sum(RHO[:200]) / 400, 0.77, 0.006) and len(STEP) == 2
ALT = ("Picture a: a box from 0 to 1 nanometre whose floor is at 0 in the left half and at 1 electronvolt in the right half. Black "
       "lines for the levels at 0.71, 2.05 and 3.88 electronvolts, each a little above a grey dashed line at 0.38, 1.50 and 3.38. Picture b: "
       "two densities against the place. The grey one is a symmetric hill in the middle with the height 2. The red one is higher and "
       "its top lies left of the middle, at 0.38 nanometres.")


@figure("q2-11-step", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def step(a, b):
    g = ph.Frame(a, (0, 1), (0, 4.4), box=(0, 0, 4.2, 3.2))
    a.region([g(0.5, 0), g(1, 0), g(1, 1), g(0.5, 1)], color="ink", k=0.85)
    a.path([g(0, 0), g(0.5, 0), g(0.5, 1), g(1, 1)], color="ink", width=style.CURVE)
    g.axes("x", "E", "nm", "eV", xticks=(0, 0.5, 1), yticks=(0, 1, 2, 3, 4), over=(0.35, 0.2), grid=False)
    a.segment(g(1, 0), g(1, 4.4), color="ink", width=style.AXIS)
    for e, f in zip(NEW, OLD):
        a.segment(g(0, f), g(1, f), color="muted", width=style.AXIS, dash="dashed")
        a.segment(g(0, e), g(1, e), color="ink", width=style.CURVE)
    f = ph.Frame(b, (0, 1), (0, 3), box=(0, 0, 4.2, 3.2))
    f.axes("x", r"|\psi_1|^2", "nm", "nm^{-1}", xticks=(0, 0.5, 1), yticks=(0, 1, 2, 3), over=(0.35, 0.2), grid=False)
    b.segment(f(0.5, 0), f(0.5, 2.9), color="muted", width=style.CTRL, dash="dashed")
    b.path([f(i / 200, 2 * math.sin(math.pi * i / 200) ** 2) for i in range(201)], color="muted", width=style.CURVE)
    b.curve([f(i / 400, r) for i, r in enumerate(RHO)])
    b.text(f(0.52, 2.45), "with", pos="right", color="accent")
    b.text(f(0.76, 1.35), "without", pos="right", color="muted")
    a.caption, b.caption = "the levels", "the lowest state"

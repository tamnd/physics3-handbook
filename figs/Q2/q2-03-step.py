"""Q2, Chapter 3, fig:tnl-step. A step of 1.0 eV and an electron of 1.5 eV (ex:tnl-step): the three waves, each drawn
with its wavelength (1.00 and 1.73 nm) and its height (1, 0.27 and 1.27), and the potential below them.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03 import STEP  # noqa: E402

S, B, C = 1.7, STEP.back.real, 1 + STEP.back.real                    # cm for a nanometre, B/A, C/A
assert f"{B:.2f} {C:.2f}" == "0.27 1.27"
ALT = ("Two parts, one above the other. Below, the potential energy runs along zero, jumps up by U 0 at x = 0 and "
       "stays there. A dashed line at the energy E runs above the step. Above, three waves. On the left the wave A "
       "runs to the right, and under it the low wave B runs to the left with the same wavelength. On the right the "
       "wave C runs to the right. It is a little higher than A, and its wavelength is 1.7 times as long.")


@figure("q2-03-step", size=(FULL, 2.9), alt=ALT)
def step(c):
    for x0, x1, y, k, amp, way, name in ((-2.6, -0.3, 3.7, STEP.k, 1, 1, "A"), (-2.6, -0.3, 2.35, STEP.k, B, -1, "B"),
                                         (0.3, 2.6, 3.7, STEP.out.real, C, 1, "C")):
        xs = [x0 + (x1 - x0) * i / 200 for i in range(201)]
        c.path([(S * x, y + 0.5 * amp * math.cos(k * x)) for x in xs], color="accent", width=style.CURVE)
        tip, tail = (x1, x1 - 0.7) if way > 0 else (x0, x0 + 0.7)
        c.arrow((S * tail + 0.95 * way, y), (S * tip + 0.6 * way, y), color="ink", width=style.CURVE)
        c.label((S * x0 - (0.7 if way < 0 else 0.1), y), name, pos="left", gap=5)
    c.region([(0, 0), (S * 2.8, 0), (S * 2.8, 0.8), (0, 0.8)], color="muted", k=0.7)
    c.path([(-S * 2.8, 0), (0, 0), (0, 0.8), (S * 2.8, 0.8)], color="ink", width=style.CURVE)
    c.segment((-S * 2.8, 1.2), (S * 2.8, 1.2), color="muted", width=style.CTRL, dash="dashed")
    c.label((-S * 2.8, 1.2), "E", pos="left", gap=4)
    c.label((-S * 2.8, 0), "0", pos="left", gap=4)
    c.label((S * 2.8, 0.8), "U_0", pos="right", gap=4)
    c.label((0, 0), "x = 0", pos="below", gap=4)

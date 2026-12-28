"""Q2, Chapter 5, fig:brk-clock. The two components of four states as hands of clocks: the length is the size of the amplitude
and the direction its phase.
"""

import cmath
import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import CM, CP, inner, ket  # noqa: E402

TURN = cmath.exp(1j * math.pi / 3)
STATES = [tuple(complex(z) for z in s) for s in (ket(45), ket(135), CP, (TURN * CP[0], TURN * CP[1]))]
assert abs(abs(inner(STATES[2], STATES[3])) - 1) < 1e-12 and abs(inner(CM, STATES[3])) < 1e-12
ALT = ("Four pairs of clocks, each with one hand of the same length. State a, 45 degrees: both hands point to "
       "the right. State b, 135 degrees: the left hand points to the left and the right hand to the right. State "
       "c, C plus: the left hand points to the right and the right hand points up. State d: the left hand points "
       "60 degrees above the right, and the right hand is a right angle ahead of it.")


@figure("q2-05-clock", size=(FULL, 1.45), panels=4, cols=4, share=True, alt=ALT)
def clock(*cs):
    for c, s, name in zip(cs, STATES, (r"$45^\circ$", r"$135^\circ$", r"$\lvert\mathrm{C}_+\rangle$", "both hands turned")):
        for x, z, lab in zip((0, 1.6), s, "HV"):
            c.circle((x, 0), 0.72, color="muted", width=style.AXIS)
            c.segment((x, 0), (x + 0.72, 0), color="light", width=style.AXIS)
            c.arrow((x, 0), (x + 0.92 * z.real, 0.92 * z.imag), color="accent", width=style.CURVE)
            c.label((x, -0.74), rf"\mathrm{{{lab}}}", pos="below", size="footnotesize", gap=3)
        c.view(-0.8, 2.4, -1.1, 0.8)
        c.caption = name

"""Q2, Chapter 3, fig:tnl-smooth. Two smooth steps U_0/(1 + exp(-x/L)) of 1.0 eV that rise from 10 % to 90 % over
0.1 and 0.5 nm, and R of an electron of 1.5 eV against this width, from the exact formula (asserted in _q2_03.py).
"""

import math
import os
import sys

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03 import STEP, smooth  # noqa: E402

ALT = ("Panel a: the potential energy over x from minus 0.6 to 0.6 nanometres. The solid curve jumps from 0 to 1 "
       "electronvolt almost like a step. The dashed curve rises to the same height gently, over half a nanometre. "
       "Panel b: R on a logarithmic scale against the width of the rise from 0 to 1 nanometre. The curve starts "
       "level at 0.07 and bends down into a straight fall, to 0.004 at 0.5 and 0.00003 at 1.0.")


@figure("q2-03-smooth", size=(FULL, 2.4), panels=2, alt=ALT)
def smooth_step(a, b):
    g = ph.Frame(a, (-0.6, 0.6), (0, 1.1), box=(0, 0, 4.6, 3.6))
    g.axes("x", "U", "nm", "eV", xticks=[-0.5, 0, 0.5], yticks=[0, 0.5, 1], over=(0.12, 0.05))
    for w, col, dash in ((0.1, "accent", None), (0.5, "ink", "dashed")):
        s = 2 * math.log(9) / w
        g.curve(lambda x, s=s: 1 / (1 + math.exp(-s * x)), n=300, color=col, **({"dash": dash} if dash else {}))
    f = ph.Frame(b, (0, 1), (-5, 0), box=(0, 0, 4.6, 3.6))
    f.axes("w", "R", "nm", "", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1], yticks=[-5, -4, -3, -2, -1, 0],
           yticklabels=["10^{-5}", "10^{-4}", "0.001", "0.01", "0.1", "1"], over=(0.12, 0.05))
    f.curve(lambda w: math.log10(smooth(1.5, 1, w) if w > 1e-6 else STEP.r), n=200, color="accent")
    b.point(f(0.1, math.log10(smooth(1.5, 1, 0.1))), color="accent", r=2.6)
    b.point(f(0.5, math.log10(smooth(1.5, 1, 0.5))), color="ink", r=2.6)
    a.caption, b.caption = "two steps", "the reflection"

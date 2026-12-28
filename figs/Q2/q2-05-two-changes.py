"""Q2, Chapter 5, fig:brk-two-changes. Three states that turn together, and three states that a result puts on one axis.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import ket  # noqa: E402

START, TURN = (15, 40, -25), 60
ALT = ("Picture a: three grey dashed arrows of length 1, and three black ones. The black ones are the grey ones turned "
       "together by 60 degrees, and a curved arrow shows the turn. Picture b: three black arrows of length 1 in different "
       "directions. Dashed lines run from their tips to a level axis. One red arrow of length 1 lies on this axis.")


@figure("q2-05-two-changes", size=(FULL, 2.3), panels=2, share=True, alt=ALT)
def two_changes(a, b):
    for c in (a, b):
        c.path([ket(t) for t in range(-50, 125, 3)], color="muted", width=style.CTRL, dash="dashed")
        c.view(-0.65, 1.5, -0.65, 1.2)
    for t in START:
        a.arrow((0, 0), ket(t), color="muted", width=style.AXIS)
        a.arrow((0, 0), ket(t + TURN), color="ink", width=style.VECTOR)
        b.segment(ket(t), (ket(t)[0], 0), color="muted", width=style.CTRL, dash="dashed")
        b.arrow((0, 0), ket(t), color="ink", width=style.VECTOR)
    arc = [(1.12 * u, 1.12 * v) for u, v in (ket(t) for t in range(-10, 36, 3))]
    a.path(arc, color="accent", width=style.VECTOR)
    a.arrow(arc[-1], tuple(1.12 * x for x in ket(41)), color="accent", width=style.VECTOR)
    b.segment((-0.3, 0), (1.3, 0), color="muted", width=style.AXIS)
    b.arrow((0, 0), (1, 0), color="accent", width=style.CURVE)
    a.caption, b.caption = "between two measurements", "at a measurement"

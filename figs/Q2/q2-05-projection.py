"""Q2, Chapter 5, fig:brk-projection. The part of a state that a result keeps, and the stretch to the length 1.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import ket, near  # noqa: E402

T = 50
P = ket(T)[0]
assert near(P, 0.643, 3)
ALT = ("Picture a: a black arrow of length 1 leans up at 50 degrees. A dashed line falls from its tip to a level axis. "
       "The shadow on the axis is red and 0.64 long. Picture b: the red shadow on the level axis, and a longer black "
       "arrow under it that ends on a dashed circle of radius 1.")


@figure("q2-05-projection", size=(FULL, 2.1), panels=2, share=True, alt=ALT)
def projection(a, b):
    for c in (a, b):
        c.segment((-0.2, 0), (1.35, 0), color="muted", width=style.AXIS)
        c.segment((0, -0.2), (0, 1.15), color="muted", width=style.AXIS)
        c.path([ket(t) for t in range(-14, 95, 3)], color="muted", width=style.CTRL, dash="dashed")
        c.label((1.35, 0), r"\lvert a_1\rangle", pos="right", size="footnotesize")
        c.label((0, 1.15), r"\lvert a_2\rangle", pos="above", size="footnotesize")
        c.view(-0.3, 1.75, -0.4, 1.35)
    a.segment((P, 0), ket(T), color="muted", width=style.CTRL, dash="dashed")
    a.right_angle((P, 0), (0, 0), ket(T))
    a.arrow((0, 0), ket(T), color="ink", width=style.CURVE)
    a.arrow((0, 0), (P, 0), color="accent", width=2.0)
    a.label(ket(T), r"\lvert\psi\rangle", pos="above right", size="footnotesize")
    a.label((P / 2, 0), r"\hat{P}_1\lvert\psi\rangle", pos="below", size="footnotesize", gap=5)
    b.arrow((0, 0), (1, 0), color="ink", width=style.CURVE)
    b.arrow((0, 0), (P, 0), color="accent", width=2.0)
    b.label((0.86, 0), r"\lvert\psi'\rangle", pos="below", size="footnotesize", gap=5)
    b.label((P / 2, 0), r"\hat{P}_1\lvert\psi\rangle", pos="above", size="footnotesize", gap=5)
    a.caption, b.caption = "the part", "the new state"

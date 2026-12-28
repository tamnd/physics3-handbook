"""Q2, Chapter 5, fig:brk-plane. The state (0.6, 0.48, 0.64) of three cells and its part in the plane of the cells 2 and 3.
"""

import math
import os
import sys

from phb.figlib import WIDE, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import near  # noqa: E402

E = ((0.0, 1.0), (1.0, -0.12), (0.55, 0.32))
S, PART, NEW = (0.6, 0.48, 0.64), (0, 0.48, 0.64), (0, 0.6, 0.8)
assert near(sum(x * x for x in S), 1, 9) and near(sum(x * x for x in PART), 0.64, 9) and near(0.48 / 0.8, 0.6, 9)
ALT = ("Three axes in space. Axis 1 points up, the axes 2 and 3 lie in a grey floor. A black arrow stands above the "
       "floor. A dashed line falls from its tip straight down to the floor, to the tip of a dashed shadow. A red arrow "
       "lies on the floor in the direction of the shadow and is longer. It ends on a quarter of a circle.")


def at(v):
    return sum(a * e[0] for a, e in zip(v, E)), sum(a * e[1] for a, e in zip(v, E))


@figure("q2-05-plane", size=(WIDE, 2.5), alt=ALT)
def plane(c):
    c.region([at(v) for v in ((0, 0, 0), (0, 1.15, 0), (0, 1.15, 1.15), (0, 0, 1.15))], color="muted", k=0.82)
    c.path([at((0, math.cos(t * math.pi / 60), math.sin(t * math.pi / 60))) for t in range(31)], color="muted",
           width=style.CTRL, dash="dashed")
    for i, v in enumerate(((1.15, 0, 0), (0, 1.3, 0), (0, 0, 1.3))):
        c.arrow((0, 0), at(v), color="ink", width=style.AXIS)
        c.label(at(v), rf"\lvert {i + 1}\rangle", pos=("above", "right", "above")[i], size="footnotesize")
    c.arrow((0, 0), at(NEW), color="accent", width=style.CURVE)
    c.segment((0, 0), at(PART), color="ink", width=style.VECTOR, dash="dashed")
    c.segment(at(S), at(PART), color="muted", width=style.CTRL, dash="dashed")
    c.arrow((0, 0), at(S), color="ink", width=style.CURVE)
    c.label(at(S), r"\lvert\psi\rangle", pos="above", size="footnotesize")
    c.label(at(NEW), r"\lvert\psi'\rangle", pos="above right", size="footnotesize")
    c.view(-0.4, 2.0, -0.35, 1.35)

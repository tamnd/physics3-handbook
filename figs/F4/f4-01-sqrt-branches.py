"""F4, Chapter 1, fig:anf-sqrt-branches. One walk round the origin takes the square root to its other branch.

(a) The z plane: the unit circle walked counterclockwise from z = 1 (arrow); the cut of the principal root along the
negative real axis (accent). (b) The w plane: the root that changes smoothly on the walk, w = e^{it/2} for the angle
t walked. The first round (accent) takes w from 1 to -1 through i; a second round (dashed) takes it on through -i
back to 1. The principal root, Re w > 0 or w = iy with y >= 0, is the shaded right half plane; the smooth root leaves
it at i, where the walk crosses the cut (asserted: e^{i pi/2} = i and e^{i pi} = -1).
"""

import math

import numpy as np
from _f4_01 import zaxes

from phb.figlib import WIDE, figure, style

assert abs(np.exp(1j * math.pi / 2) - 1j) < 1e-15 and abs(np.exp(1j * math.pi) + 1) < 1e-15

ALT = ("(a) The z plane with the unit circle, an arrow running counterclockwise from 1, and a thick coloured line, "
       "the cut, along the negative real axis. (b) The w plane with its right half shaded. A coloured half circle "
       "runs from 1 up through i to minus 1, and a dashed half circle runs from minus 1 down through minus i back "
       "to 1. Dots mark the start at 1 and the end of the first round at minus 1.")


@figure("f4-01-sqrt-branches", size=(WIDE, 1.9), panels=2, share=True, alt=ALT)
def sqrt_branches(a, b):
    a.view(-1.6, 1.6, -1.5, 1.6)
    zaxes(a, -1.4, 1.4, -1.3, 1.3, xticks=[-1, 1], yticks=[-1, 1])
    a.segment((-1.4, 0.0), (0.0, 0.0), color="accent", width=2.0)
    a.circle((0.0, 0.0), 1.0, color="ink", width=style.VECTOR)
    t = np.radians(np.linspace(20, 40, 10))
    a.path(np.stack([np.cos(t), np.sin(t)], 1), color="ink", width=style.VECTOR, arrow="->")
    a.point((1.0, 0.0), "z = 1", pos="below right", r=2.0)
    a.caption = "one round in the z plane"

    b.view(-1.6, 1.6, -1.5, 1.6)
    b.region([(0.015, -1.3), (1.4, -1.3), (1.4, 1.3), (0.015, 1.3)], color="accent", k=0.88)
    zaxes(b, -1.4, 1.4, -1.3, 1.3, xticks=[-1, 1], yticks=[-1, 1], names=("u", "v"))
    t = np.linspace(0, math.pi, 100)
    b.path(np.stack([np.cos(t), np.sin(t)], 1), color="accent", width=style.CURVE)
    t2 = np.linspace(math.pi, 2 * math.pi, 100)
    b.path(np.stack([np.cos(t2), np.sin(t2)], 1), color="ink", width=style.VECTOR, dash="dashed")
    tt = np.linspace(0.45, 0.6, 8) * math.pi
    b.path(np.stack([np.cos(tt), np.sin(tt)], 1), color="accent", width=style.CURVE, arrow="->")
    b.point((1.0, 0.0), "w = 1", pos="below right", r=2.0)
    b.point((-1.0, 0.0), "w = -1", pos="below left", r=2.0, color="accent", lcolor="accent")
    b.caption = "the root in the w plane"

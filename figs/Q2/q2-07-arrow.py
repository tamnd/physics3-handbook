"""Q2, Chapter 7, fig:agm-arrow. The angular momentum of a particle on its way, and the three components of the arrow.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07 import flat  # noqa: E402

L = (0.75, 0.95, 1.35)
ALT = ("Picture a: a flat ring in perspective, the path of a particle around a centre. An arrow r leads from the centre to the "
       "particle, an arrow p along the path, and a red arrow L stands upright on the ring. Picture b: a red arrow L in a box "
       "with three edges along the axes x, y and z. The lengths of the edges are Lx, Ly and Lz.")


@figure("q2-07-arrow", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def arrow(a, b):
    def at(t, r=1.5, z=0.0):
        return flat((r * math.cos(t), r * math.sin(t), z))

    a.path([at(i * math.pi / 60) for i in range(120)], color="muted", width=style.VECTOR, closed=True)
    t = math.radians(65)
    p = at(t)
    tip = flat((1.5 * math.cos(t) - 1.05 * math.sin(t), 1.5 * math.sin(t) + 1.05 * math.cos(t), 0))
    a.arrow((0, 0), p, color="ink", width=style.VECTOR)
    a.arrow(p, tip, color="ink", width=style.VECTOR)
    a.arrow((0, 0), flat((0, 0, 1.6)), color="accent", width=style.CURVE)
    a.point((0, 0), color="ink", r=1.8)
    a.point(p, color="ink", r=3.0)
    a.label((p[0] / 2, p[1] / 2), r"\mathbf{r}", pos="below", size="footnotesize", gap=4)
    a.label(tip, r"\mathbf{p}", pos="right", size="footnotesize", gap=3)
    a.label(flat((0, 0, 1.6)), r"\mathbf{L}", pos="right", size="footnotesize", gap=4)
    for i, n in enumerate("xyz"):
        e = [0, 0, 0]
        e[i] = 1.9
        b.arrow((0, 0), flat(e), color="muted", width=style.AXIS)
        b.label(flat(e), n, pos=("below left", "right", "above")[i], size="footnotesize")
    for i in range(3):
        for j in range(4):
            q = [0, 0, 0]
            u, v = [k for k in range(3) if k != i]
            q[u], q[v] = L[u] * (j & 1), L[v] * (j >> 1)
            r = list(q)
            r[i] = L[i]
            b.segment(flat(q), flat(r), color="ink" if j == 0 else "muted", width=style.CURVE if j == 0 else style.CTRL,
                      dash="solid" if j == 0 else "dashed")
    b.arrow((0, 0), flat(L), color="accent", width=style.CURVE)
    b.label(flat(L), r"\mathbf{L}", pos="above right", size="footnotesize", gap=3)
    b.label(flat((L[0] / 2, 0, 0)), "L_x", pos="above left", size="footnotesize", gap=2)
    b.label(flat((0, L[1] / 2, 0)), "L_y", pos="below", size="footnotesize", gap=5)
    b.label(flat((0, 0, L[2] / 2)), "L_z", pos="left", size="footnotesize", gap=4)
    a.caption, b.caption = "a particle on its way", "three components"

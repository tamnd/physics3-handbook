"""Q2, Chapter 5, fig:brk-lab-setup. The lab with three films above the light sensor of a phone, not to scale.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import ket  # noqa: E402

ALT = ("Picture a, from the side: a phone lies on a table between two piles of books. A pane lies on the piles. On the "
       "pane lie three thin sheets, film 3, the disc with film 2, and film 1 on top. A lamp hangs above, and a dashed "
       "line runs from it through the films to the phone. Picture b, from above: a round disc with a square film in the "
       "middle. A line on the disc points up to the right. Marks around the disc stand every ten degrees. The angle "
       "between the line and the arrow of film 1 is theta.")


def slab(c, x0, x1, y0, y1, color="muted", k=0.7):
    c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, k=k, edge="ink")


@figure("q2-05-lab-setup", size=(FULL, 2.7), panels=2, share=False, alt=ALT)
def lab_setup(a, b):
    a.segment((-0.2, 0), (5.6, 0), color="ink", width=style.CURVE)
    for x in (0.0, 4.2):
        for i in range(3):
            slab(a, x + 0.05 * (i % 2), x + 1.15 + 0.05 * (i % 2), 0.3 * i, 0.3 * i + 0.3, k=0.85)
    slab(a, 1.6, 3.8, 0, 0.14, color="ink", k=0.5)
    slab(a, 0.3, 5.1, 0.9, 0.98, k=0.95)
    slab(a, 2.2, 3.2, 1.0, 1.08, color="accent", k=0.5)
    slab(a, 1.5, 3.9, 1.22, 1.3, color="accent", k=0.8)
    slab(a, 2.2, 3.2, 1.44, 1.52, color="accent", k=0.5)
    a.segment((2.7, 3.2), (2.7, 0.16), color="ink", width=style.CTRL, dash="dashed")
    a.circle((2.7, 3.4), 0.22, color="ink", width=style.VECTOR)
    a.text((2.95, 3.4), "lamp", pos="right", size="footnotesize", gap=4)
    a.text((3.95, 1.26), "disc with film 2", pos="right", size="footnotesize", gap=4)
    a.text((3.25, 1.6), "film 1", pos="above right", size="footnotesize", gap=2)
    a.segment((1.15, 1.2), (2.12, 1.05), color="ink", width=style.CTRL)
    a.text((1.15, 1.26), "film 3", pos="left", size="footnotesize", gap=3)
    a.text((2.7, 0), "phone", pos="below", size="footnotesize", gap=4)
    a.view(-0.3, 6.7, -0.6, 3.8)
    t, (u, v) = 40, ket(40)
    b.circle((0, 0), 1.0, color="ink", width=style.AXIS)
    b.region([(0.42 * (p * u - q * v), 0.42 * (p * v + q * u)) for p, q in ((-1, -1), (1, -1), (1, 1), (-1, 1))],
             color="accent", k=0.75, edge="ink")
    for s in range(0, 360, 10):
        r = 1.2 if s % 90 else 1.28
        b.segment(tuple(1.08 * x for x in ket(s)), tuple(r * x for x in ket(s)), color="muted", width=style.CTRL)
    b.arrow((-0.3 * u, -0.3 * v), (0.98 * u, 0.98 * v), color="ink", width=style.VECTOR)
    b.segment((0, 0), (1.05, 0), color="muted", width=style.VECTOR, dash="dashed")
    b.angle((0, 0), (1, 0), ket(t), r=26, label=r"\theta")
    b.label((1.28, 0), r"0^\circ", pos="right", size="footnotesize")
    b.label((0, 1.28), r"90^\circ", pos="above", size="footnotesize")
    b.view(-1.5, 1.8, -1.4, 1.65)
    a.caption, b.caption = "from the side", "the disc from above"

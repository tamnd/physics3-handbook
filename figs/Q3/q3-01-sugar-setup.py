"""Q3, Chapter 1, fig:sym-sugar-setup. The sugar lab from the side and from above.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q3_01 import DEG  # noqa: E402

BETA = 26
ALT = ("Picture a, from the side: a lamp on a table between two piles of books. A pane lies on the piles, and a sheet of paper is under it. On the pane lies a film, and on it stands a glass that is "
       "half full. A disc with a second film lies on the rim. A red arrow goes up from the lamp through all of them to an eye. Picture b, from above: a disc with a round hole and a ring with marks "
       "around it. A dashed line across it points up, to zero. A red line is turned by 26 degrees to the right of it, and an arc between the two is marked beta.")


def box(c, x0, x1, y0, y1, color="muted", k=0.7):
    c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, k=k, edge="ink")


@figure("q3-01-sugar-setup", size=(FULL, 3.0), panels=2, share=False, alt=ALT)
def setup(a, b):
    a.segment((-2.6, 0), (2.6, 0), color="ink", width=style.CURVE)
    for s in (-1, 1):
        for i in range(3):
            box(a, min(1.2 * s, 2.3 * s), max(1.2 * s, 2.3 * s), 0.4 * i, 0.4 * i + 0.4, k=0.85)
    box(a, -0.4, 0.4, 0, 0.3, k=0.5)
    a.circle((0, 0.5), 0.22, color="ink", width=style.AXIS)
    box(a, -2.0, 2.0, 1.2, 1.32, k=0.95)
    a.segment((-0.9, 1.12), (0.9, 1.12), color="muted", width=style.CURVE)
    box(a, -1.0, 1.0, 1.32, 1.42, color="ink", k=0.5)
    a.region([(-0.85, 1.5), (0.85, 1.5), (0.85, 2.9), (-0.85, 2.9)], color="accent", k=0.88)
    a.path([(-0.85, 3.6), (-0.85, 1.48), (0.85, 1.48), (0.85, 3.6)], color="ink", width=style.CURVE)
    box(a, -1.15, 1.15, 3.6, 3.7, color="ink", k=0.5)
    a.arrow((0, 0.75), (0, 4.6), color="accent", width=style.VECTOR)
    a.path([(-0.35, 4.85), (-0.15, 5.0), (0.15, 5.0), (0.35, 4.85), (0.15, 4.7), (-0.15, 4.7), (-0.35, 4.85)], color="ink", width=style.VECTOR)
    a.point((0, 4.85), color="ink")
    for q, y, words in (((1.15, 3.65), 3.65, "second film"), ((0.85, 2.3), 2.5, "liquid"), ((1.0, 1.37), 1.75, "first film"), ((0.4, 0.15), 0.0, "lamp")):
        if words != "lamp":
            a.segment(q, (2.6, y), color="muted", width=style.CTRL)
            a.text((2.6, y), words, pos="right", size="footnotesize", gap=2)
    a.text((0, -0.05), "lamp", pos="below", size="footnotesize", gap=3)
    a.text((0.45, 4.85), "eye", pos="right", size="footnotesize", gap=2)
    a.view(-2.7, 4.9, -0.6, 5.2)
    b.circle((0, 0), 2.0, color="ink", width=style.AXIS)
    b.circle((0, 0), 1.55, color="ink", width=style.AXIS)
    b.circle((0, 0), 0.75, color="ink", width=style.VECTOR, fill="light")
    for t in range(0, 360, 10):
        r = 1.72 if t % 30 else 1.8
        b.segment((1.55 * math.sin(t * DEG), 1.55 * math.cos(t * DEG)), (r * math.sin(t * DEG), r * math.cos(t * DEG)), color="ink", width=style.AXIS)
    b.segment((0, -1.55), (0, 1.55), color="muted", width=style.VECTOR, dash="dashed")
    u = (math.sin(BETA * DEG), math.cos(BETA * DEG))
    b.segment((-1.55 * u[0], -1.55 * u[1]), (1.55 * u[0], 1.55 * u[1]), color="accent", width=style.CURVE)
    b.path([(1.15 * math.sin(t * DEG), 1.15 * math.cos(t * DEG)) for t in range(0, BETA + 1, 2)], color="accent", width=style.VECTOR)
    b.label((1.3 * math.sin(13 * DEG), 1.3 * math.cos(13 * DEG)), r"\beta", pos="center", color="accent")
    b.label((0, 2.0), "0", pos="above", size="footnotesize", gap=3)
    b.view(-2.3, 2.3, -2.3, 2.5)
    a.caption, b.caption = "from the side", "from above"

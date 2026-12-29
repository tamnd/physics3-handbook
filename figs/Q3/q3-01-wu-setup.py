"""Q3, Chapter 1, fig:sym-wu-setup. The idea of the experiment with cobalt-60, and its two runs as mirror images of each other. Not to scale.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q3_01 import DEG  # noqa: E402

ALT = ("Picture a: a grey block in a closed vessel with a thin red layer on its top. Above the layer hangs a small plate at the lower end of a rod, and the rod "
       "leads up out of the vessel to a light detector. One gamma counter stands beside the vessel, another one above it. The windings of a coil are "
       "drawn as small circles on both sides of the block. Picture b: on the left of a double line a block with its counter on top, an arrow I that points up and a current "
       "that goes around with its front side to the right. On the right the same block with the counter on top, the arrow points down, and the front side of the "
       "current goes to the left.")


def box(c, x0, x1, y0, y1, color="muted", k=0.7):
    c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, k=k, edge="ink")


def run(c, x, s):
    box(c, x - 0.7, x + 0.7, 0, 1.5, k=0.85)
    box(c, x - 0.7, x + 0.7, 1.5, 1.6, color="accent", k=0.3)
    box(c, x - 0.35, x + 0.35, 3.75, 4.1, k=0.5)
    c.arrow((x, 0.95 - 0.6 * s), (x, 0.95 + 0.6 * s), color="accent", width=1.4 * style.CURVE)
    c.label((x + 0.12, 0.95), r"\mathbf{I}", pos="right", color="accent", gap=2)
    e = [(x + 1.15 * math.sin(t * DEG), 0.65 - 0.4 * math.cos(t * DEG)) for t in range(-140, 141, 5)]
    c.path(e, color="ink", width=style.AXIS)
    p = e[len(e) // 2 - 3 * s], e[len(e) // 2 + 3 * s]
    c.arrow(p[0], p[1], color="ink", width=style.VECTOR)


@figure("q3-01-wu-setup", size=(FULL, 3.0), panels=2, share=False, alt=ALT)
def setup(a, b):
    a.path([(-1.7, 4.6), (-1.7, -0.6), (1.7, -0.6), (1.7, 4.6)], color="ink", width=style.CURVE)
    a.segment((-1.7, 4.6), (-0.12, 4.6), color="ink", width=style.CURVE)
    a.segment((0.12, 4.6), (1.7, 4.6), color="ink", width=style.CURVE)
    box(a, -0.8, 0.8, 0, 1.6, k=0.85)
    box(a, -0.8, 0.8, 1.6, 1.72, color="accent", k=0.3)
    box(a, -0.35, 0.35, 2.55, 2.75, color="ink", k=0.6)
    box(a, -0.12, 0.12, 2.75, 5.1, k=0.95)
    box(a, -0.4, 0.4, 5.1, 5.7, k=0.6)
    for s in (-1, 1):
        for i in range(5):
            a.circle((1.3 * s, 0.45 + 0.42 * i), 0.13, color="ink", width=style.AXIS)
    box(a, 2.1, 2.8, 1.3, 2.0, k=0.5)
    box(a, -1.6, -0.9, 5.1, 5.7, k=0.5)
    a.arrow((0.25, 1.75), (0.18, 2.5), color="accent", width=style.VECTOR)
    for q, words in (((0.8, 1.66), "cobalt-60"), ((0.35, 2.65), "crystal that flashes"), ((0.4, 5.4), "light detector")):
        a.segment(q, (3.0, q[1] + (0.6 if q[1] < 2 else 0.4 if q[1] < 3 else 0)), color="muted", width=style.CTRL)
        a.text((3.0, q[1] + (0.6 if q[1] < 2 else 0.4 if q[1] < 3 else 0)), words, pos="right", size="footnotesize", gap=2)
    a.text((2.85, 1.6), "gamma counter", pos="right", size="footnotesize", gap=2)
    a.segment((0.8, 0.3), (3.0, 0.5), color="muted", width=style.CTRL)
    a.text((3.0, 0.5), "cold crystal", pos="right", size="footnotesize", gap=2)
    a.segment((1.3, 0.32), (3.0, -0.3), color="muted", width=style.CTRL)
    a.text((3.0, -0.3), "coil", pos="right", size="footnotesize", gap=2)
    a.view(-2.0, 6.1, -0.9, 6.0)
    run(b, -1.6, 1)
    run(b, 1.6, -1)
    for x in (-0.05, 0.05):
        b.segment((x, -0.4), (x, 4.5), color="ink", width=style.AXIS)
    b.text((-1.6, 4.1), "counter", pos="above", size="footnotesize", gap=3)
    b.view(-3.0, 3.0, -0.8, 4.8)
    a.caption, b.caption = "the apparatus", "one run and its image"

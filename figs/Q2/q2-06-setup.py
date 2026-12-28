"""Q2, Chapter 6, fig:cmt-setup. The path of the molecules from above, not to scale, for a wide and a narrow second slit.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_06 import L1, L2, near  # noqa: E402

assert near(L1 + L2, 2.46, 2)
ALT = ("Two pictures from above. An oven at the left, a first slit, a second slit and a thin laser beam at the right. In "
       "picture a the second slit is wide, and the grey path of the molecules opens a little behind it. In picture b the "
       "second slit is very narrow, and behind it the path opens to a broad fan.")


def beam(c, half, end):
    c.region([(-0.1, 0.45), (0.8, 0.45), (0.8, -0.45), (-0.1, -0.45)], color="muted", k=0.8, edge="ink")
    c.region([(0.8, 0.1), (1.6, 0.16), (1.6, -0.16), (0.8, -0.1)], color="accent", k=0.8)
    c.region([(1.6, 0.16), (3.4, half), (3.4, -half), (1.6, -0.16)], color="accent", k=0.8)
    c.region([(3.4, half), (5.4, end), (5.4, -end), (3.4, -half)], color="accent", k=0.8)
    for x, h in ((1.6, 0.16), (3.4, half)):
        for s in (1, -1):
            c.segment((x, s * h), (x, s * 1.0), color="ink", width=style.CURVE)
    c.segment((5.4, -1.15), (5.4, 1.15), color="ink", width=style.VECTOR, dash="dashed")
    c.text((0.35, 0.45), "oven", pos="above", size="footnotesize", gap=3)
    c.text((5.4, 1.15), "laser", pos="above", size="footnotesize", gap=3)
    c.label((1.6, 1.0), r"10\,\mu\mathrm{m}", pos="above", size="footnotesize", gap=3)
    c.label((3.4, 1.0), "a", pos="above", size="footnotesize", gap=3)
    c.label((2.5, -1.0), r"1.13\,\mathrm{m}", pos="center", size="footnotesize")
    c.label((4.4, -1.0), r"1.33\,\mathrm{m}", pos="center", size="footnotesize")
    c.view(-0.2, 5.7, -1.3, 1.6)


@figure("q2-06-setup", size=(FULL, 1.8), panels=2, share=True, alt=ALT)
def setup(a, b):
    beam(a, 0.3, 0.5)
    beam(b, 0.035, 1.0)
    a.caption, b.caption = "a wide slit", "a narrow slit"

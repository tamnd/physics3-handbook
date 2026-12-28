"""Q2, Chapter 7, fig:agm-beam. A beam with l = 1 in two magnets, and the chances against the tilt.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07b import near  # noqa: E402

def chances(beta):
    x = math.cos(math.radians(beta))
    return (1 + x) ** 2 / 4, (1 - x * x) / 2, (1 - x) ** 2 / 4


assert all(near(sum(chances(b)), 1, 9) for b in range(0, 181, 10)) and near(chances(90)[1], 0.5, 9)
ALT = ("Picture a: a beam comes from the left into a box with an upright arrow. Three beams leave it, marked 1, 0 and minus 1. The upper one is red "
       "and goes into a second box with an arrow that is tilted by beta. Three beams leave the second box, marked P plus, P zero and P minus. "
       "Picture b: three curves against beta from 0 to 180 degrees. P plus falls from 1 to 0, P minus rises from 0 to 1, and P zero "
       "rises to one half at 90 degrees and falls again. P plus and P minus are both one quarter at 90 degrees.")


@figure("q2-07-beam", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def beam(a, b):
    a.view(-1.3, 5.6, -2.5, 2.9)
    b.view(-0.75, 5.4, -0.8, 3.7)
    a.arrow((-1.2, 0), (0, 0), color="ink", width=style.CURVE)
    out = {1: 1.15, 0: 0.0, -1: -1.15}
    for m, y in out.items():
        col = "accent" if m == 1 else "ink"
        end = (2.6, y) if m == 1 else (2.2, y)
        a.segment((1.0, 0.35 * y), (1.75, y), color=col, width=style.VECTOR)
        a.arrow((1.75, y), end, color=col, width=style.CURVE if m == 1 else style.VECTOR)
        if m < 1:
            a.label(end, str(m), pos="right", size="footnotesize", gap=3)
    a.label((1.75, 1.15), "m_l = 1", pos="above", size="footnotesize", gap=4)
    a.path([(0, -0.8), (1, -0.8), (1, 0.8), (0, 0.8)], color="ink", width=style.VECTOR, closed=True, fill="ink!10", layer=1)
    a.arrow((0.5, -0.5), (0.5, 0.55), color="ink", width=style.VECTOR)
    a.label((0.5, 0.8), r"\mathbf{z}", pos="above", size="footnotesize", gap=3)
    x, y, r = 3.15, 1.15, 0.55
    a.path([(x - r, y - 0.8), (x + r, y - 0.8), (x + r, y + 0.8), (x - r, y + 0.8)], color="ink", width=style.VECTOR, closed=True, fill="ink!10", layer=1)
    t = math.radians(35)
    foot = (x - 0.22, y - 0.45)
    a.segment(foot, (foot[0], foot[1] + 1.05), color="muted", width=style.CTRL, dash="dashed")
    a.arrow(foot, (foot[0] + 1.05 * math.sin(t), foot[1] + 1.05 * math.cos(t)), color="ink", width=style.VECTOR)
    a.arc(foot, 0.6, 90 - 35, 90, color="ink", width=style.CTRL)
    a.label((foot[0] + 0.6 * math.sin(t / 2), foot[1] + 0.6 * math.cos(t / 2)), r"\beta", pos="above", size="footnotesize", gap=2)
    for s, name in ((1, "P_+"), (0, "P_0"), (-1, "P_-")):
        q = (x + r + 0.75, y + 0.85 * s)
        a.segment((x + r, y + 0.3 * s), q, color="ink", width=style.VECTOR)
        a.arrow(q, (q[0] + 0.45, q[1]), color="ink", width=style.VECTOR)
        a.label((q[0] + 0.45, q[1]), name, pos="right", size="footnotesize", gap=2)
    g = ph.Frame(b, (0, 180), (0, 1), box=(0, 0, 4.2, 2.9))
    g.axes("", "", "", "", xticks=[0, 90, 180], yticks=[0, 0.5, 1], over=(0.3, 0.3))
    b.label((4.5, 0), r"\beta\ ({}^\circ)", pos="right", size="footnotesize", gap=3)
    b.text((0, 3.2), "chance", pos="right", size="footnotesize", gap=4)
    for i, (col, dash, name, at, pos) in enumerate((("accent", "solid", "P_+", 40, "above right"), ("ink", "solid", "P_0", 90, "above"), ("accent", "dashed", "P_-", 140, "above left"))):
        g.curve(lambda t: chances(t)[i], color=col, dash=dash)
        b.label(g(at, chances(at)[i]), name, pos=pos, size="footnotesize", gap=3)
    a.caption, b.caption = "two magnets", "the chances"

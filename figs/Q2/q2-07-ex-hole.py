"""Q2, Chapter 7, exr:agm-first-bound. The function u(r) at the energy zero in the smallest hole that holds a state.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07b import bessel, near  # noqa: E402

def value(l, x):
    """u at r = xR: the free function inside, and outside a constant for l = 0 and 1/r for l = 1."""
    k = math.pi / 2 if l == 0 else math.pi
    return bessel(l, k * x) if x <= 1 else bessel(l, k) / x ** l


for l in (0, 1):  # the slopes agree at the rim
    d = 1e-5
    assert near((value(l, 1) - value(l, 1 - d)) / d, (value(l, 1 + d) - value(l, 1)) / d, 3)
ALT = ("Two curves of u against r from 0 to 3 R, with a grey area for the hole up to R. a: the curve rises as a quarter of a wave to 1 at the rim "
       "and then stays level. b: the curve starts flat, has its top at about 0.9 R and goes down slowly outside, to one third of the "
       "rim value at 3 R.")


@figure("q2-07-ex-hole", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def hole(*panels):
    for l, p in enumerate(panels):
        p.view(-0.4, 5.2, -0.7, 3.3)
        g = ph.Frame(p, (0, 3.1), (0, 1.2), box=(0, 0, 4.6, 2.6))
        g.axes("", "", "", "", xticks=[1, 2, 3], yticks=[], xticklabels=["R", "2R", "3R"], over=(0.3, 0.3), grid=False)
        p.label((4.9, 0), "r", pos="above", size="footnotesize", gap=3)
        p.label((0, 2.9), "u", pos="right", size="footnotesize", gap=4)
        p.path([g(0, 0), g(1, 0), g(1, 1.2), g(0, 1.2)], color=None, width=0, closed=True, fill="ink!10", layer=0)
        p.segment(g(1, 0), g(1, 1.2), color="muted", width=style.CTRL, dash="dashed")
        g.curve(lambda x: value(l, x), 0, 3.05)
        p.caption = f"$l = {l}$"
